#!/usr/bin/env python3
"""Smoke tests for Codex/Claude installation and overwrite safety."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install_skills.py"


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(INSTALLER), *args], capture_output=True, text=True)


def check_agent(agent: str, target_dir: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp)
        dry = run("--agent", agent, "--project", str(project), "--skill", "1c-project-discovery")
        assert dry.returncode == 0, dry.stderr
        destination = project / target_dir / "1c-project-discovery"
        assert not destination.exists(), f"{agent} dry-run created files"

        apply = run("--agent", agent, "--project", str(project), "--skill", "1c-project-discovery", "--apply")
        assert apply.returncode == 0, apply.stderr
        assert (destination / "SKILL.md").is_file()
        assert (destination / "agents" / "openai.yaml").is_file()

        marker = destination / "local-note.txt"
        marker.write_text("user change", encoding="utf-8")
        conflict = run("--agent", agent, "--project", str(project), "--skill", "1c-project-discovery", "--apply")
        assert conflict.returncode == 0, conflict.stderr
        assert marker.read_text(encoding="utf-8") == "user change", "existing directory was overwritten"

        forced = run("--agent", agent, "--project", str(project), "--skill", "1c-project-discovery", "--apply", "--force")
        assert forced.returncode == 0, forced.stderr
        assert not marker.exists(), "explicit force did not replace destination"


def main() -> int:
    check_agent("codex", ".agents/skills")
    check_agent("claude", ".claude/skills")

    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp)
        unknown = run("--agent", "codex", "--project", str(project), "--skill", "../outside")
        assert unknown.returncode == 2, "path traversal or unknown skill was accepted"

    print("Проверки установщика Codex/Claude пройдены.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
