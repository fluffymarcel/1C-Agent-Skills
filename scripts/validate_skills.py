#!/usr/bin/env python3
"""Validate Agent Skills metadata, layout, references, and authoring constraints."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED = {"name", "description"}
WORKFLOW_HEADINGS = ("## Workflow", "## Decision workflow", "## Lesson protocol")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError("YAML frontmatter has no closing delimiter")
    raw = text[4:end]
    body = text[end + 4:].lstrip("\n")
    try:
        import yaml
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("frontmatter must be a YAML mapping")
        return {str(k): str(v) for k, v in data.items()}, body
    except ImportError:
        values: dict[str, str] = {}
        for line in raw.splitlines():
            if not line.strip():
                continue
            if ":" not in line or line.startswith((" ", "\t")):
                raise ValueError("fallback parser accepts only simple top-level fields; install PyYAML")
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")
        return values, body


def check_relative_links(skill_file: Path, body: str) -> list[str]:
    errors: list[str] = []
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", body):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        part = target.split("#", 1)[0]
        if part and not (skill_file.parent / part).resolve().exists():
            errors.append(f"broken relative link: {target}")
    return errors


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return ["missing SKILL.md"]
    try:
        text = skill_file.read_text(encoding="utf-8")
        data, body = parse_frontmatter(text)
    except (UnicodeError, ValueError) as exc:
        return [str(exc)]
    missing = REQUIRED - set(data)
    if missing:
        errors.append("missing frontmatter field(s): " + ", ".join(sorted(missing)))
    name, description = data.get("name", ""), data.get("description", "")
    if len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append("name must be <=64 chars, lowercase letters/numbers/hyphens")
    if name != skill_dir.name:
        errors.append(f"name '{name}' does not match directory '{skill_dir.name}'")
    if not description:
        errors.append("description must not be empty")
    if len(description) > 1024 or "<" in description or ">" in description:
        errors.append("description exceeds limits or contains XML delimiters")
    lines = len(text.splitlines())
    if lines > 500:
        errors.append(f"SKILL.md has {lines} lines; move details to references")
    if not body.strip():
        errors.append("skill body is empty")
    if not any(heading in body for heading in WORKFLOW_HEADINGS):
        errors.append("missing recognizable workflow/decision/lesson section")
    errors.extend(check_relative_links(skill_file, body))
    refs = skill_dir / "references"
    if refs.exists() and not refs.is_dir():
        errors.append("references must be a directory")
    return errors


def main() -> int:
    if not SKILLS_ROOT.is_dir():
        print("ERROR: skills/ directory does not exist")
        return 1
    dirs = sorted(p for p in SKILLS_ROOT.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not dirs:
        print("ERROR: no skill directories found")
        return 1
    bad = False
    for folder in dirs:
        errors = validate_skill(folder)
        if errors:
            bad = True
            for error in errors:
                print(f"ERROR: {folder.relative_to(ROOT)}: {error}")
        else:
            print(f"OK: {folder.name}")
    if bad:
        return 1
    print(f"Validated {len(dirs)} skill(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
