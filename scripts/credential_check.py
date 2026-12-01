#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""credential_check.py - catch credential and customer identifiers before they ship.

memory_check.py guards the git-ignored instance; specs_sync.py guards the mirror.
This guards the shipped toolkit itself (and, with --history, what was committed).
It reports file:line and a label only - never the matched value.

Usage
  python scripts/credential_check.py            # shipped files
  python scripts/credential_check.py --history  # also scan unique git blobs

Exit codes
  0  no issue (warnings are human decisions)
  1  at least one issue
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

from _paths import REPO

ISSUE, WARN = "issue", "warning"

# Mirrors closeout.py SHIPPED / TEXT_SUFFIX on purpose: this script also runs alone.
SHIPPED = ("config", "docs", "plugins", "registries", "scripts", "templates")
ROOT_FILES = ("AGENTS.md", "SECURITY.md", "README.md", "CHANGELOG.md",
              "install.ps1", "LICENSE")
TEXT_SUFFIX = {".md", ".py", ".ps1", ".json", ".yml", ".yaml", ".ts", ".js",
               ".txt", ".sh", ".xml"}

# label -> (regex, value group). A captured value is used only for classification.
PATTERNS = [
    ("password", re.compile(r"(?i)\b(sap_password|password|passwd|pwd|passphrase)\s*[:=]\s*[\"']?([^\"'\s,;#)\]}]{3,})"), 2),
    ("secret/token/key", re.compile(r"(?i)\b(client_secret|secret|api[_-]?key|apikey|access[_-]?token|refresh[_-]?token|auth[_-]?token|token)\s*[:=]\s*[\"']?([^\"'\s,;#)\]}]{3,})"), 2),
    ("logon id", re.compile(r"(?i)\b(username|user_name|userid|user_id|logon[_-]?user|login)\s*[:=]\s*[\"']?([^\"'\s,;#)\]}]{2,})"), 2),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), 0),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), 0),
    ("provider token", re.compile(r"\b(AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,})\b"), 0),
    ("url user:pass", re.compile(r"[a-zA-Z][a-zA-Z0-9+.-]*://[^/\s:@]+:[^/\s@]+@"), 0),
    ("basic auth", re.compile(r"(?i)\bBasic\s+[A-Za-z0-9+/=]{16,}"), 0),
    ("customer id", re.compile(r"\b(?:[A-Z]{2,4}K\d{6}|10\d{8})\b"), 0),
]

RULE_WORD = re.compile(r"(?i)never|do not|don't|must not|forbid|h[a-z]*m|ไม่เก็บ|ไม่บันทึก|ไม่เขียน")
# Only known code forms are exempt. A blanket "contains $ / ( / =" exemption lets a
# real secret such as Abc$d1234xyz pass the guard (F1/E2).
CODE_CALL = re.compile(r"(?i)^(?:re\.(?:search|compile|match|findall)|Get-|Set-|Invoke-|Read-|ConvertFrom-|New-|Test-)\b")
SCRIPT_PATH = re.compile(r"(?i)^(?:[\\/]|\.?[\\/]).*\.ps1$|^(?:[\w-]+[\\/]).*\.ps1$")
PLACEHOLDER = re.compile(
    r"(?i)^(<[^>]+>|\$\{?\w+\}?|\{\{.*\}\}|x{3,}|\*{3,}|your[_-]?|changeme|"
    r"example|dummy|placeholder|sample|test[_-]?|demo|none|null|true|false|"
    r"env[_-]?|getenv|process\.env|credential[_-]?manager|keychain|"
    r"admin|guest|root|anonymous|user|localhost)$"
)


def benign(value, line):
    """Classification only; the caller never prints this value."""
    v = value.strip().strip('"\'')
    if not v:
        return True
    if v.startswith("$") or re.match(r"(?i)^Basic\s+\$", v):
        return True                      # variable, not a literal value
    if CODE_CALL.match(v) or SCRIPT_PATH.match(v):
        return True                      # known code call or script path in help text
    if PLACEHOLDER.fullmatch(v):
        return True
    if RULE_WORD.search(line) and PLACEHOLDER.fullmatch(v):
        return True
    if re.search(r"@(example\.(com|org)|test\.|sample\.|localhost)", v, re.I):
        return True
    return False


def scan_text(text, origin, include_customer_ids=False):
    """Yield (label, level, line number) - no matched values leave this function."""
    for n, line in enumerate(text.splitlines(), 1):
        for label, rx, group in PATTERNS:
            if label == "customer id" and not include_customer_ids:
                continue
            m = rx.search(line)
            if not m:
                continue
            value = m.group(group) if group and m.lastindex and m.lastindex >= group else m.group(0)
            if benign(value, line):
                continue
            level = WARN if label == "customer id" else ISSUE
            yield label, level, n


def shipped_paths():
    paths = [REPO / name for name in ROOT_FILES]
    for folder in SHIPPED:
        paths += list((REPO / folder).rglob("*"))
    return [p for p in paths if p.is_file() and p.suffix.lower() in TEXT_SUFFIX]


def check(findings, warnings, include_customer_ids=False):
    """Called by closeout.py. Appends (level, scope, message) tuples.

    Customer IDs stay opt-in: shipped docs legitimately carry example TR numbers
    and allowlists, so closeout must not cry wolf on every one of them.
    """
    hits = {}
    for path in shipped_paths():
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for label, level, line in scan_text(text, path, include_customer_ids):
            hits.setdefault((label, level), []).append((path.relative_to(REPO).as_posix(), line))
    for (label, level), rows in sorted(hits.items()):
        target = findings if level == ISSUE else warnings
        places = ", ".join(f"{p}:{n}" for p, n in rows[:4])
        hint = "review - examples and allowlists can be legitimate" if label == "customer id" else "remove before push"
        target.append((level, "credential",
                       f"{len(rows)} shipped hit(s) [{label}]: {places} - {hint}"))


def history_hits():
    """Unique blobs in git history. Slower; intended for manual audit."""
    out = []
    try:
        raw = subprocess.check_output(
            ["git", "-C", str(REPO), "rev-list", "--objects", "--all"],
            stderr=subprocess.DEVNULL)
    except (OSError, subprocess.CalledProcessError):
        return out
    seen = set()
    for row in raw.decode("utf-8", "replace").splitlines():
        parts = row.split(" ", 1)
        if len(parts) != 2:
            continue
        oid, path = parts
        if oid in seen:
            continue
        seen.add(oid)
        try:
            blob = subprocess.check_output(
                ["git", "-C", str(REPO), "cat-file", "blob", oid],
                stderr=subprocess.DEVNULL)
        except (OSError, subprocess.CalledProcessError):
            continue
        if b"\0" in blob[:8000]:
            continue
        for label, level, line in scan_text(blob.decode("utf-8", "replace"), path, True):
            out.append((level, path, line, label))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--history", action="store_true", help="also scan unique git blobs")
    ap.add_argument("--customer-ids", action="store_true",
                    help="also flag transport/document numbers (review: examples are legitimate)")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

    findings, warnings = [], []
    check(findings, warnings, args.customer_ids)
    print("shipped files scanned:", len(shipped_paths()))
    for level, scope, message in findings + warnings:
        print(("!" if level == ISSUE else "~"), scope, message)

    if args.history:
        hits = history_hits()
        by_label = {}
        for level, path, line, label in hits:
            by_label[(level, label)] = by_label.get((level, label), 0) + 1
        print("history hits (unique per blob):", len(hits))
        for (level, label), count in sorted(by_label.items()):
            print(("!" if level == ISSUE else "~"), label, count)
        if hits:
            print("history is immutable without a force push - see SECURITY.md")

    print("issues", len(findings), "warnings", len(warnings))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
