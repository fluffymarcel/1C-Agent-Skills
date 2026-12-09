#!/usr/bin/env python3
"""Validate the minimal Agent Skills structure used by this repository.

This intentionally avoids third-party YAML dependencies. It accepts the
simple single-line name and description fields used by the current skills.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FIELD_RE = {
    "name": re.compile(r"^name:\s*(.+?)\s*$", re.MULTILINE),
    "description": re.compile(r'^description:\s*"?(.+?)"?\s*$', re.MULTILINE),
}


def fail(path: Path, message: str) -> None:
    print(f"ERROR: {path.relative_to(ROOT)}: {message}")


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return ["missing SKILL.md"]

    content = skill_file.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        return ["SKILL.md must start with YAML frontmatter"]

    closing = content.find("\n---", 4)
    if closing < 0:
        return ["YAML frontmatter has no closing delimiter"]

    frontmatter = content[4:closing]
    body = content[closing + 4:].strip()
    if not body:
        errors.append("skill body is empty")

    values: dict[str, str] = {}
    for field, pattern in FIELD_RE.items():
        match = pattern.search(frontmatter)
        if not match:
            errors.append(f"missing required frontmatter field: {field}")
        else:
            values[field] = match.group(1).strip()

    name = values.get("name", "")
    description = values.get("description", "")

    if name:
        if len(name) > 64:
            errors.append("name exceeds 64 characters")
        if not NAME_RE.fullmatch(name):
            errors.append("name must use lowercase letters, numbers, and single hyphens")
        if name != skill_dir.name:
            errors.append(f"name '{name}' does not match directory '{skill_dir.name}'")

    if description:
        if len(description) > 1024:
            errors.append("description exceeds 1024 characters")
        if "<" in description or ">" in description:
            errors.append("description must not contain XML tag delimiters")

    return errors


def main() -> int:
    if not SKILLS_ROOT.is_dir():
        print("ERROR: skills/ directory does not exist")
        return 1

    skill_dirs = sorted(path for path in SKILLS_ROOT.iterdir() if path.is_dir())
    if not skill_dirs:
        print("ERROR: no skill directories found")
        return 1

    failed = False
    for skill_dir in skill_dirs:
        errors = validate_skill(skill_dir)
        if errors:
            failed = True
            for error in errors:
                fail(skill_dir, error)
        else:
            print(f"OK: {skill_dir.name}")

    if failed:
        return 1

    print(f"Validated {len(skill_dirs)} skill(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
