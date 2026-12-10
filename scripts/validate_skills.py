#!/usr/bin/env python3
"""Validate Agent Skills frontmatter, standalone skill links, README catalogues and Markdown links."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

SKILL_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_FENCE = re.compile(r"^---\s*$")
FENCE_OPEN = re.compile(r"^\s{0,3}(\x60{3,}|~{3,})")
LINK_START = re.compile(r"!?\[[^\]]*\]\(")
INLINE_CODE = re.compile(r"(\x60+)(.+?)\1")
ALLOWED_FRONTMATTER_FIELDS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
README_CATALOGUES = ("README.md", "README.uk.md", "README.en.md")


class UniqueKeyLoader(yaml.SafeLoader):
    """Safe YAML loader that rejects duplicate keys at every mapping depth."""


def construct_unique_mapping(loader: UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False):
    mapping = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in mapping
        except TypeError as exc:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                "found an unhashable mapping key",
                key_node.start_mark,
            ) from exc
        if duplicate:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeyLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    construct_unique_mapping,
)


def parse_frontmatter(text: str, path: Path, errors: list[str]) -> tuple[dict, str]:
    """Parse YAML frontmatter using SafeLoader and reject malformed delimiters."""
    lines = text.splitlines()
    if not lines or not FRONTMATTER_FENCE.fullmatch(lines[0]):
        errors.append(f"{path}: missing YAML frontmatter opening delimiter")
        return {}, ""

    end = next(
        (index for index in range(1, len(lines)) if FRONTMATTER_FENCE.fullmatch(lines[index])),
        None,
    )
    if end is None:
        errors.append(f"{path}: missing YAML frontmatter closing delimiter")
        return {}, ""

    raw_frontmatter = "\n".join(lines[1:end])
    try:
        metadata = yaml.load(raw_frontmatter, Loader=UniqueKeyLoader)
    except yaml.YAMLError as exc:
        errors.append(f"{path}: invalid YAML frontmatter: {exc}")
        return {}, "\n".join(lines[end + 1 :]).strip()

    if not isinstance(metadata, dict):
        errors.append(f"{path}: YAML frontmatter must be a mapping")
        return {}, "\n".join(lines[end + 1 :]).strip()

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
    unknown_fields = sorted(
        str(key) for key in metadata if key not in ALLOWED_FRONTMATTER_FIELDS
    )
    if unknown_fields:
        errors.append(
            f"{path}: unsupported frontmatter fields: {', '.join(unknown_fields)}"
        )

    name = metadata.get("name")
    description = metadata.get("description")
    expected = path.parent.name

    if not isinstance(name, str) or not name.strip():
        errors.append(f"{path}: frontmatter must define a non-empty string name")
    else:
        name = name.strip()
        if name != expected:
            errors.append(f"{path}: name '{name}' does not match directory '{expected}'")
        if not SKILL_NAME.fullmatch(name) or len(name) > 64:
            errors.append(f"{path}: invalid skill name '{name}'")

    if not isinstance(description, str) or not description.strip():
        errors.append(f"{path}: frontmatter must define a non-empty string description")
    elif len(description) > 1024:
        errors.append(f"{path}: description exceeds 1024 characters")

    if "license" in metadata and not isinstance(metadata["license"], str):
        errors.append(f"{path}: 'license' must be a string")

    if "compatibility" in metadata:
        compatibility = metadata["compatibility"]
        if not isinstance(compatibility, str):
            errors.append(f"{path}: 'compatibility' must be a string")
        elif not compatibility.strip():
            errors.append(f"{path}: 'compatibility' must not be empty")
        elif len(compatibility) > 500:
            errors.append(f"{path}: compatibility exceeds 500 characters")

    if "allowed-tools" in metadata and not isinstance(metadata["allowed-tools"], str):
        errors.append(f"{path}: 'allowed-tools' must be a string")

    if "metadata" in metadata:
        custom = metadata["metadata"]
        if not isinstance(custom, dict):
            errors.append(f"{path}: 'metadata' must be a mapping of string keys to string values")
        elif any(not isinstance(key, str) or not isinstance(value, str) for key, value in custom.items()):
            errors.append(f"{path}: 'metadata' must contain only string keys and string values")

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

    parts = path.relative_to(root).parts
    is_skill_file = len(parts) >= 3 and parts[0] == "skills"
    skill_root = (root / parts[0] / parts[1]).resolve() if is_skill_file else None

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

            if is_skill_file and skill_root is not None:
                try:
                    destination.relative_to(skill_root)
                except ValueError:
                    errors.append(
                        f"{path}: standalone Skill links must stay inside {skill_root.relative_to(root.resolve())}: {target}"
                    )
                    continue

            if not destination.exists():
                errors.append(f"{path}: broken local link: {target}")


def check_readme_skill_catalogues(root: Path, skill_files: list[Path], errors: list[str]) -> None:
    """Ensure every public README lists every skill exactly once."""
    expected = {path.relative_to(root).as_posix() for path in skill_files}
    root_resolved = root.resolve()

    for readme_name in README_CATALOGUES:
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
        "YAML frontmatter, standalone Skill links, README catalogues and local links are valid."
    )
    print("External URL availability and 1C runtime behavior are not checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
