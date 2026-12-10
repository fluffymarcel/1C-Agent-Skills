#!/usr/bin/env python3
"""Validate 1C Agent Skills metadata and repository-local Markdown links.

This is a documentation/repository check only. It does not execute BSL, invoke
1C:Enterprise, validate external URLs, or prove runtime correctness.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
FRONTMATTER_KEY = re.compile(r"^(name|description):\s*(.*?)\s*$")


def unquote_yaml_scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def check_skill(path: Path, errors: list[str]) -> None:
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path}: cannot read UTF-8 file: {exc}")
        return

    lines = text.splitlines()
    if len(lines) > 500:
        errors.append(f"{path}: {len(lines)} lines; keep SKILL.md at or below 500 lines")

    if not lines or lines[0].strip() != "---":
        errors.append(f"{path}: missing YAML frontmatter opening delimiter")
        return

    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        errors.append(f"{path}: missing YAML frontmatter closing delimiter")
        return

    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        match = FRONTMATTER_KEY.match(line)
        if match:
            metadata[match.group(1)] = unquote_yaml_scalar(match.group(2))

    name = metadata.get("name", "")
    description = metadata.get("description", "")
    expected = path.parent.name

    if not name:
        errors.append(f"{path}: frontmatter must define name")
    elif name != expected:
        errors.append(f"{path}: name '{name}' does not match directory '{expected}'")
    elif not SKILL_NAME.fullmatch(name) or len(name) > 64:
        errors.append(f"{path}: invalid skill name '{name}'")

    if not description:
        errors.append(f"{path}: frontmatter must define description")
    elif len(description) > 1024:
        errors.append(f"{path}: description exceeds 1024 characters")


def check_markdown_links(path: Path, root: Path, errors: list[str]) -> None:
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path}: cannot read Markdown file: {exc}")
        return

    for match in LINK.finditer(text):
        raw_target = match.group(1).strip()
        if not raw_target:
            continue

        # Markdown links may include an optional quoted title after the target.
        target = raw_target
        if target.startswith("<") and ">" in target:
            target = target[1 : target.index(">")]
        else:
            target = target.split(maxsplit=1)[0]

        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue

        destination = (path.parent / unquote(parsed.path)).resolve()
        try:
            destination.relative_to(root.resolve())
        except ValueError:
            errors.append(f"{path}: local link escapes repository: {target}")
            continue

        if not destination.exists():
            errors.append(f"{path}: broken local link: {target}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root (defaults to the parent of scripts/)",
    )
    args = parser.parse_args()
    root = args.root.resolve()

    if not root.is_dir():
        print(f"Repository root does not exist: {root}", file=sys.stderr)
        return 2

    skills_root = root / "skills"
    if not skills_root.is_dir():
        print(f"Missing skills directory: {skills_root}", file=sys.stderr)
        return 2

    errors: list[str] = []
    skill_files = sorted(skills_root.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("skills/: no SKILL.md files found")

    for skill_file in skill_files:
        check_skill(skill_file, errors)

    markdown_files = sorted(root.rglob("*.md"))
    for markdown_file in markdown_files:
        if ".git" not in markdown_file.parts:
            check_markdown_links(markdown_file, root, errors)

    if errors:
        print(f"Validation failed with {len(errors)} issue(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Validated {len(skill_files)} skills and {len(markdown_files)} Markdown files. "
        "Local links and skill metadata are valid."
    )
    print("This check does not validate external URLs or 1C runtime behavior.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
