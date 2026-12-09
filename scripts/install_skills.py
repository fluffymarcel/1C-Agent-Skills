#!/usr/bin/env python3
"""Install canonical skills to Codex or Claude Code project folders.

Dry-run is the default. Existing destinations are preserved unless --force
is explicitly supplied. The canonical skills/ tree is never modified.
"""
from __future__ import annotations
import argparse
import shutil
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SKILLS=ROOT/"skills"
HOST_DIRS={"codex":".agents/skills","claude":".claude/skills"}

def main()->int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent",choices=sorted(HOST_DIRS),required=True)
    parser.add_argument("--project",type=Path,default=Path.cwd())
    parser.add_argument("--skill",action="append",help="Skill directory name; repeat to select multiple.")
    parser.add_argument("--dry-run",action="store_true",help="Show operations without copying (default).")
    parser.add_argument("--apply",action="store_true",help="Perform installation.")
    parser.add_argument("--force",action="store_true",help="Replace existing destination directories.")
    args=parser.parse_args()
    if args.dry_run and args.apply:
        parser.error("--dry-run and --apply cannot be combined")
    project=args.project.expanduser().resolve()
    if not project.is_dir():
        print(f"ERROR: project directory does not exist: {project}",file=sys.stderr)
        return 2
    chosen=args.skill or sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    for name in chosen:
        if Path(name).name!=name or not (SKILLS/name/"SKILL.md").is_file():
            print(f"ERROR: invalid or unknown skill: {name}",file=sys.stderr)
            return 2
    target_root=project/HOST_DIRS[args.agent]
    plan=[(SKILLS/name,target_root/name) for name in chosen]
    for source,target in plan:
        action="REPLACE" if target.exists() and args.force else ("SKIP-CONFLICT" if target.exists() else "COPY")
        print(f"{action}: {source.relative_to(ROOT)} -> {target}")
    if not args.apply:
        print("Dry-run only. Add --apply to execute.")
        return 0
    target_root.mkdir(parents=True,exist_ok=True)
    for source,target in plan:
        if target.exists():
            if not args.force:
                continue
            shutil.rmtree(target)
        shutil.copytree(source,target)
        print(f"INSTALLED: {target}")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
