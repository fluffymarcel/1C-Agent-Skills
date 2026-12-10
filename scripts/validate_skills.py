#!/usr/bin/env python3
"""Validate Agent Skills metadata and repository-local Markdown links.

This is a repository/documentation check. It does not execute BSL, invoke
1C:Enterprise, validate external URLs, or prove runtime correctness.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_KEY = re.compile(r"^([A-Za-z0-9_-]+):(?:\s*(.*))?$")
FENCE_OPEN = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})")
LINK_START = re.compile(r"!?\[[^\]]*\]\(")
INLINE_CODE = re.compile(r"(\x60+)(.+?)\1")


def parse_scalar(raw: str, *, path: Path, key: str, errors: list[str]) -> str:
    """Parse the simple scalar forms used for required frontmatter fields."""
    value = raw.strip()
    if not value:
        return ""

    if value.startswith('"'):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            errors.append(f"{path}: malformed double-quoted YAML scalar for '{key}'")
            return ""
        if not isinstance(parsed, str):
            errors.append(f"{path}: '{key}' must be a string")
            return ""
        return parsed

    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            errors.append(f"{path}: malformed single-quoted YAML scalar for '{key}'")
            return ""
        return value[1:-1].replace("''", "'")

    return re.split(r"\s+#", value, maxsplit=1)[0].rstrip()


def parse_frontmatter(text: str, path: Path, errors: list[str]) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        errors.append(f"{path}: missing YAML frontmatter opening delimiter")
        return {}, ""

    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        errors.append(f"{path}: missing YAML frontmatter closing delimiter")
        return {}, ""

    metadata: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = FRONTMATTER_KEY.match(line)
        if not match:
            continue

        key, raw_value = match.group(1), match.group(2) or ""
        if key in metadata:
            errors.append(f"{path}: duplicate frontmatter key '{key}'")
            continue
        metadata[key] = parse_scalar(raw_value, path=path, key=key, errors=errors)

    return metadata, "\n".join(lines[end + 1 :]).strip()


def check_skill(path: Path, errors: list[str]) -> None:
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path}: cannot read UTF-8 file: {exc}")
        return

    lines = text.splitlines()
    if len(lines) > 500:
        errors.append(f"{path}: {len(lines)} lines; keep SKILL.md at or below 500 lines")

    metadata, body = parse_frontmatter(text, path, errors)
    name = metadata.get("name", "")
    description = metadata.get("description", "")
    expected = path.parent.name

    if not name:
        errors.append(f"{path}: frontmatter must define a non-empty name")
    else:
        if name != expected:
            errors.append(f"{path}: name '{name}' does not match directory '{expected}'")
        if not SKILL_NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{path}: invalid skill name '{name}'")

    if not description:
        errors.append(f"{path}: frontmatter must define a non-empty description")
    elif len(description) > 1024:
        errors.append(f"{path}: description exceeds 1024 characters")

    if not body:
        errors.append(f"{path}: Markdown instructions after frontmatter are empty")


def visible_markdown_lines(text: str):
    """Yield lines outside fenced and inline code, where links are not active."""
    fence_char = ""
    fence_size = 0

    for line in text.splitlines():
        fence_match = FENCE_OPEN.match(line)
        if fence_char:
            if fence_match:
                marker = fence_match.group(1)
                if marker[0] == fence_char and len(marker) >= fence_size:
                    fence_char = ""
                    fence_size = 0
            continue

        if fence_match:
            marker = fence_match.group(1)
            fence_char = marker[0]
            fence_size = len(marker)
            continue

        yield INLINE_CODE.sub("", line)


def extract_link_targets(line: str):
    """Extract inline Markdown destinations, including balanced parentheses."""
    for match in LINK_START.finditer(line):
        index = match.end()
        while index < len(line) and line[index].isspace():
            index += 1

        if index >= len(line):
            continue

        if line[index] == "<":
            end = line.find(">", index + 1)
            if end < 0:
                continue
            target = line[index + 1 : end]
        else:
            start = index
            depth = 0
            escaped = False
            while index < len(line):
                char = line[index]
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == "(":
                    depth += 1
                elif char == ")":
                    if depth == 0:
                        break
                    depth -= 1
                elif char.isspace() and depth == 0:
                    break
                index += 1
            target = line[start:index]

        if target:
            yield target.replace(r"\)", ")").replace(r"\(", "(")


def check_markdown_links(path: Path, root: Path, errors: list[str]) -> None:
    try:
        text = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        errors.append(f"{path}: cannot read Markdown file: {exc}")
        return

    for line in visible_markdown_lines(text):
        for target in extract_link_targets(line):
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



def check_readme_skill_catalogues(root: Path, skill_files: list[Path], errors: list[str]) -> None:
    """Ensure every public README lists every skill exactly once."""
    expected = {path.relative_to(root).as_posix() for path in skill_files}
    root_resolved = root.resolve()

    for readme_name in ("README.md", "README.uk.md", "README.en.md"):
        readme = root / readme_name
        if not readme.is_file():
            errors.append(f"missing README catalogue: {readme_name}")
            continue
        try:
            text = readme.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{readme}: cannot read UTF-8 file: {exc}")
            continue

        actual: set[str] = set()
        duplicates: set[str] = set()
        for line in visible_markdown_lines(text):
            for target in extract_link_targets(line):
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc or not parsed.path:
                    continue
                destination = (readme.parent / unquote(parsed.path)).resolve()
                try:
                    relative = destination.relative_to(root_resolved).as_posix()
                except ValueError:
                    continue
                if relative.startswith("skills/") and relative.endswith("/SKILL.md"):
                    if relative in actual:
                        duplicates.add(relative)
                    actual.add(relative)

        missing = sorted(expected - actual)
        stale = sorted(actual - expected)
        if missing:
            errors.append(f"{readme_name}: skills missing from catalogue: {', '.join(missing)}")
        if stale:
            errors.append(f"{readme_name}: stale skill links: {', '.join(stale)}")
        if duplicates:
            errors.append(f"{readme_name}: duplicate skill links: {', '.join(sorted(duplicates))}")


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
    skill_dirs = sorted(path for path in skills_root.iterdir() if path.is_dir())
    if not skill_dirs:
        errors.append("skills/: no skill directories found")

    skill_files = []
    for skill_dir in skill_dirs:
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{skill_dir}: missing SKILL.md")
            continue
        skill_files.append(skill_file)
        check_skill(skill_file, errors)

    check_readme_skill_catalogues(root, skill_files, errors)

    ignored_dirs = {".git", ".venv", "node_modules", "__pycache__", ".pytest_cache"}
    markdown_files = []
    for markdown_file in root.rglob("*.md"):
        relative_parts = markdown_file.relative_to(root).parts
        if any(part in ignored_dirs for part in relative_parts):
            continue
        markdown_files.append(markdown_file)
        check_markdown_links(markdown_file, root, errors)

    if errors:
        print(f"Validation failed with {len(errors)} issue(s):")
        for error in errors:
            print(f"- {error}")
        return 1

    print(
        f"Validated {len(skill_files)} skills and {len(markdown_files)} Markdown files. "
        "Required frontmatter and repository-local links are valid."
    )
    print("External URL availability and 1C runtime behavior are not checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
