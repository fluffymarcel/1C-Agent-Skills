#!/usr/bin/env python3
"""Smoke tests for installer dry-run/conflict/force behavior."""
from __future__ import annotations
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
INSTALLER=ROOT/"scripts"/"install_skills.py"

def run(*args:str)->subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable,str(INSTALLER),*args],capture_output=True,text=True)

def main()->int:
    with tempfile.TemporaryDirectory() as tmp:
        project=Path(tmp)
        dry=run("--agent","codex","--project",str(project),"--skill","1c-project-discovery")
        assert dry.returncode==0,dry.stderr
        destination=project/".agents"/"skills"/"1c-project-discovery"
        assert not destination.exists(),"dry-run created files"
        apply=run("--agent","codex","--project",str(project),"--skill","1c-project-discovery","--apply")
        assert apply.returncode==0,apply.stderr
        assert (destination/"SKILL.md").is_file()
        marker=destination/"local-note.txt"
        marker.write_text("user change",encoding="utf-8")
        conflict=run("--agent","codex","--project",str(project),"--skill","1c-project-discovery","--apply")
        assert conflict.returncode==0
        assert marker.read_text(encoding="utf-8")=="user change"
        force=run("--agent","codex","--project",str(project),"--skill","1c-project-discovery","--apply","--force")
        assert force.returncode==0
        assert not marker.exists()
    print("Installer smoke tests passed.")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
