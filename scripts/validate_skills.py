#!/usr/bin/env python3
"""Проверяет формат SKILL.md, метаданные Codex и локальные ссылки навыков."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CYRILLIC = re.compile(r"[А-Яа-яЁёІіЇїЄє]")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("нет YAML frontmatter в начале файла")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("не найден закрывающий ---") from exc

    values: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip():
            continue
        if line.startswith((" ", "\t")):
            raise ValueError("неожиданное вложенное поле frontmatter")
        if ":" not in line:
            raise ValueError(f"неверная строка frontmatter: {line}")
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key in values:
            raise ValueError(f"повтор поля frontmatter: {key}")
        values[key] = value
    if set(values) != {"name", "description"}:
        raise ValueError("frontmatter должен содержать только name и description")
    return values, "\n".join(lines[end + 1:])


def validate_openai_yaml(skill_dir: Path) -> list[str]:
    path = skill_dir / "agents" / "openai.yaml"
    if not path.exists():
        return []
    content = path.read_text(encoding="utf-8")
    errors = []
    if not re.search(r"^interface:\s*$", content, re.MULTILINE):
        errors.append("нет блока interface")
    for field in ("display_name", "short_description", "default_prompt"):
        match = re.search(rf'^\s{{2}}{field}:\s*"([^"]*)"\s*$', content, re.MULTILINE)
        if not match or not match.group(1).strip():
            errors.append(f"нет корректного поля {field}")
        elif field == "short_description" and len(match.group(1)) > 64:
            errors.append("short_description длиннее 64 символов")
    return errors


def validate_skill(directory: Path) -> list[str]:
    path = directory / "SKILL.md"
    if not path.is_file():
        return ["нет SKILL.md"]
    try:
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
    except (UnicodeError, ValueError) as exc:
        return [str(exc)]

    errors = []
    name = meta["name"]
    description = meta["description"]
    if not NAME_RE.fullmatch(name) or len(name) > 64:
        errors.append("некорректный name")
    if name != directory.name:
        errors.append("name не совпадает с именем каталога")
    if not description or len(description) > 1024 or "<" in description or ">" in description:
        errors.append("некорректный description")
    if description and not CYRILLIC.search(description):
        errors.append("description должен быть на русском")

    for target in LINK_RE.findall(body):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        relative = target.split("#", 1)[0]
        if relative and not (path.parent / relative).resolve().exists():
            errors.append(f"битая ссылка: {target}")

    errors.extend(validate_openai_yaml(directory))
    return errors


def main() -> int:
    if not SKILLS.is_dir():
        print("ОШИБКА: каталог skills/ не найден")
        return 1
    directories = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not directories:
        print("ОШИБКА: каталог skills/ пуст")
        return 1

    failed = False
    for directory in directories:
        errors = validate_skill(directory)
        if errors:
            failed = True
            for error in errors:
                print(f"ОШИБКА: {directory.relative_to(ROOT)}: {error}")
        else:
            print(f"OK: {directory.name}")

    if failed:
        return 1
    print(f"Проверено навыков: {len(directories)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
