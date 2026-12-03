"""Read-only preflight for a project's PROG template folder.

Usage:
    python scripts/template_gate_check.py <path-to-templates/prog>

States (and exit codes):
    EMPTY       0  no manifest, no parts -> ask the user, never pick silently
    ONE         0  exactly one template.md manifest -> skill reads its parts
    ORPHAN      1  .abap parts present but no manifest -> ask for the entry, stop
    MULTIPLE    1  two or more manifests -> stop, list them, never pick by mtime
    MISSING     1  folder does not exist -> bad input

The checker never modifies anything and never decides which template to use.
It only reports the state the skill's preflight table needs.
"""

import argparse
import sys
from pathlib import Path

MANIFEST = "template.md"


def scan(folder: Path) -> tuple[str, dict]:
    if not folder.is_dir():
        return "MISSING", {"path": str(folder)}

    manifests = sorted(
        p.name for p in folder.iterdir()
        if p.is_file() and p.name.lower() == MANIFEST
    )
    # Any other *.md at the root is a second manifest candidate on case-insensitive
    # filesystems (Template.md vs template.md) or a stray copy — report it.
    stray_md = sorted(
        p.name for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() == ".md"
        and p.name.lower() not in (MANIFEST, "readme.md")
    )
    parts = sorted(p.name for p in folder.iterdir() if p.is_file() and p.suffix.lower() == ".abap")
    variants = [p.name for p in folder.iterdir() if p.is_dir() and p.name.lower() == "variants"]

    candidates = manifests + stray_md
    if len(candidates) >= 2:
        return "MULTIPLE", {"manifests": candidates, "parts": parts}
    if candidates:
        return "ONE", {"manifests": candidates, "parts": parts, "variants": variants}
    if parts:
        return "ORPHAN", {"parts": parts}
    return "EMPTY", {"entries": sorted(p.name for p in folder.iterdir())}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", help="path to Projects/<PROJECT>/templates/prog")
    args = ap.parse_args()

    state, detail = scan(Path(args.folder))
    print(f"state: {state}")
    for key, value in detail.items():
        print(f"  {key}: {', '.join(value) if isinstance(value, list) else value}")
    return 1 if state in ("ORPHAN", "MULTIPLE", "MISSING") else 0


if __name__ == "__main__":
    sys.exit(main())
