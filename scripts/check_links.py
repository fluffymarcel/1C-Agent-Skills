#!/usr/bin/env python3
"""Check local Markdown links in the repository without network requests."""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
LINK_RE=re.compile(r"\[[^\]]*\]\(([^)]+)\)")

def main()->int:
    errors=[]
    checked=0
    for md in ROOT.rglob("*.md"):
        if any(part in {".git",".venv","node_modules"} for part in md.parts):
            continue
        try:
            text=md.read_text(encoding="utf-8")
        except UnicodeError:
            errors.append(f"{md.relative_to(ROOT)}: invalid UTF-8")
            continue
        for target in LINK_RE.findall(text):
            if target.startswith(("https://","http://","mailto:","#")):
                continue
            path_part=target.split("#",1)[0]
            if not path_part:
                continue
            checked+=1
            if not (md.parent/path_part).resolve().exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link {target}")
    if errors:
        print("\n".join("ERROR: "+e for e in errors))
        return 1
    print(f"Checked {checked} local Markdown link(s).")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
