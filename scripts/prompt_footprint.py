#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""prompt_footprint.py - measure the always-loaded prompt footprint, repeatably.

Read-only against SAP, config and registries. The only write is a JSON snapshot in
the git-ignored instance reports folder. No tokenizer is installed: all token
figures are explicit HYPOTHESIS estimates, never presented as measured tokens.

Usage
  python scripts/prompt_footprint.py                     # write a snapshot
  python scripts/prompt_footprint.py --compare <file>    # compare with an older one
  python scripts/prompt_footprint.py --no-write          # print only

Exit codes
  0  snapshot produced / comparison printed
  1  a required input could not be read
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from _paths import REPO, WORKSPACE

CONFIG_ROOT = Path(os.environ.get(
    "OPENCODE_CONFIG_ROOT", str(Path.home() / ".config" / "opencode")))
REPORTS = WORKSPACE / "memory" / "reports"

ALWAYS_FILES = {
    "global_AGENTS": CONFIG_ROOT / "AGENTS.md",
    "workspace_AGENTS": REPO.parent / "AGENTS.md",
    "toolkit_AGENTS": REPO / "AGENTS.md",
    "profile": CONFIG_ROOT / "profile.md",
}


def run(args):
    proc = subprocess.run(args, cwd=REPO, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    if proc.returncode != 0 and not proc.stdout:
        raise RuntimeError(f"{args[0]} exited {proc.returncode}: {proc.stderr[:120]}")
    return proc.stdout


def catalog():
    """registry_check --brief is read-only; the plain --check writes a report."""
    text = run([sys.executable, str(REPO / "scripts" / "registry_check.py"),
                "--check", "--brief"])
    prompt = next((l.strip() for l in text.splitlines() if l.strip().startswith("prompt:")), "")
    skills = re.search(r"skills\s+(\d[\d.]*)k", prompt)
    tools = re.search(r"tools\s+(\d[\d.]*)k", prompt)
    issues = re.search(r"issues:\s*(\d+)", text)
    return {
        "raw": prompt,
        "skills_k_approx": float(skills.group(1)) if skills else None,
        "tools_k_approx": float(tools.group(1)) if tools else None,
        "issues": int(issues.group(1)) if issues else None,
    }


def digest():
    text = run([sys.executable, str(REPO / "scripts" / "session_context.py"),
                "--no-checks"])
    return {"chars": len(text), "bytes": len(text.encode("utf-8"))}


def snapshot():
    files = {}
    for name, path in ALWAYS_FILES.items():
        if path.is_file():
            data = path.read_bytes()
            files[name] = {"path": str(path), "bytes": len(data)}
        else:
            files[name] = {"path": str(path), "bytes": None}
    cat, dig = catalog(), digest()
    file_bytes = sum(v["bytes"] or 0 for v in files.values())
    total = round((cat["skills_k_approx"] or 0) * 1000
                  + (cat["tools_k_approx"] or 0) * 1000
                  + file_bytes + dig["chars"])
    return {
        "captured_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "catalog": cat,
        "always_files": files,
        "always_file_bytes": file_bytes,
        "digest": dig,
        "combined_chars_bytes_approx": total,
        "token_estimate_HYPOTHESIS": round(total / 4),
        "note": "chars/bytes are measured; token figures are a 4-chars/token HYPOTHESIS, not a model tokenizer",
    }


def show(data):
    print("prompt footprint", data["captured_at"])
    print("  catalog skills", data["catalog"].get("skills_k_approx"), "k (approx)")
    print("  catalog tools ", data["catalog"].get("tools_k_approx"), "k (approx)")
    print("  raw          ", data["catalog"].get("raw"))
    for name, info in data["always_files"].items():
        print(f"  {name:18} {info['bytes']} B  {info['path']}")
    print("  always bytes  ", data["always_file_bytes"])
    print("  digest        ", data["digest"]["chars"], "chars /",
          data["digest"]["bytes"], "B")
    print("  combined      ", data["combined_chars_bytes_approx"], "chars+bytes (approx)")
    print("  tokens        ", data["token_estimate_HYPOTHESIS"], "HYPOTHESIS only")


def compare(old, new):
    print("prompt footprint delta")
    keys = [("catalog.skills_k", old["catalog"].get("skills_k_approx"),
             new["catalog"].get("skills_k_approx"), "k"),
            ("catalog.tools_k", old["catalog"].get("tools_k_approx"),
             new["catalog"].get("tools_k_approx"), "k"),
            ("always_file_bytes", old.get("always_file_bytes"),
             new.get("always_file_bytes"), "B"),
            ("digest.chars", old["digest"].get("chars"),
             new["digest"].get("chars"), "chars"),
            ("combined_approx", old.get("combined_chars_bytes_approx"),
             new.get("combined_chars_bytes_approx"), "chars+bytes")]
    for name, a, b, unit in keys:
        if a is None or b is None:
            continue
        delta = b - a
        print(f"  {name:20} {a} -> {b} {unit}  ({delta:+g})")
    print("  token delta HYPOTHESIS:",
          new.get("token_estimate_HYPOTHESIS", 0)
          - old.get("token_estimate_HYPOTHESIS", 0))


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--compare", metavar="FILE", help="older snapshot JSON to compare against")
    ap.add_argument("--no-write", action="store_true", help="print only, do not save")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

    data = snapshot()
    if args.compare:
        old = json.loads(Path(args.compare).read_text(encoding="utf-8"))
        compare(old, data)
        return 0
    show(data)
    if not args.no_write:
        REPORTS.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        out = REPORTS / f"prompt-footprint-{stamp}.json"
        out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                       encoding="utf-8", newline="\n")
        print("saved", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
