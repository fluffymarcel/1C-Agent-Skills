#!/usr/bin/env python3
"""Проверка формата Agent Skills, метаданных Codex, ссылок и языковых правил."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_FRONTMATTER = {"name", "description"}
CYRILLIC_RE = re.compile(r"[А-Яа-яЁёІіЇїЄє]")
WORKFLOW_RE = re.compile(
    r"^## (?:Рабочий алгоритм|Обязательный порядок решения|"
    r"Алгоритм(?: исследования| урока| диагностики| решения)?|"
    r"До написания запроса|Алгоритм урока|Workflow|Decision workflow|Lesson protocol|1\.)",
    re.MULTILINE,
)
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
OPENAI_FIELDS = ("display_name", "short_description", "default_prompt")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md должен начинаться с YAML frontmatter")
    end = text.find("\n---", 4)
    if end < 0:
        raise ValueError("В frontmatter отсутствует закрывающий разделитель")
    raw = text[4:end]
    body = text[end + 4:].lstrip("\n")
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("frontmatter должен быть YAML-словарём")
        return {str(key): str(value) for key, value in data.items()}, body
    except ImportError:
        values: dict[str, str] = {}
        for line in raw.splitlines():
            if not line.strip():
                continue
            if ":" not in line or line.startswith((" ", "\t")):
                raise ValueError("Резервный YAML-разбор принимает только простые поля верхнего уровня")
            key, value = line.split(":", 1)
            values[key.strip()] = value.strip().strip('"').strip("'")
        return values, body


def validate_local_links(source: Path, body: str) -> list[str]:
    errors: list[str] = []
    for target in LINK_RE.findall(body):
        if target.startswith(("https://", "http://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if path and not (source.parent / path).resolve().exists():
            errors.append(f"битая локальная ссылка: {target}")
    return errors


def validate_openai_metadata(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    path = skill_dir / "agents" / "openai.yaml"
    if not path.is_file():
        return ["отсутствует agents/openai.yaml"]
    text = path.read_text(encoding="utf-8")
    if not re.search(r"^interface:\s*$", text, re.MULTILINE):
        errors.append("agents/openai.yaml должен содержать interface")
    values: dict[str, str] = {}
    for field in OPENAI_FIELDS:
        match = re.search(rf'^\s{{2}}{field}:\s*"([^"]*)"\s*$', text, re.MULTILINE)
        if not match:
            errors.append(f"в agents/openai.yaml отсутствует корректное поле {field}")
        else:
            values[field] = match.group(1)
            if not values[field].strip():
                errors.append(f"поле {field} не должно быть пустым")
    if "short_description" in values and len(values["short_description"]) > 64:
        errors.append("short_description превышает 64 символа")
    return errors


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return ["отсутствует SKILL.md"]
    try:
        text = skill_file.read_text(encoding="utf-8")
        data, body = parse_frontmatter(text)
    except (UnicodeError, ValueError) as exc:
        return [str(exc)]

    fields = set(data)
    if fields != REQUIRED_FRONTMATTER:
        missing = REQUIRED_FRONTMATTER - fields
        extra = fields - REQUIRED_FRONTMATTER
        if missing:
            errors.append("отсутствует поле frontmatter: " + ", ".join(sorted(missing)))
        if extra:
            errors.append("неподдерживаемые поля frontmatter: " + ", ".join(sorted(extra)))

    name = data.get("name", "")
    description = data.get("description", "")
    if len(name) > 64 or not NAME_RE.fullmatch(name):
        errors.append("name должен содержать только строчные латинские буквы, цифры и дефисы (до 64 символов)")
    if name != skill_dir.name:
        errors.append(f"name '{name}' не совпадает с каталогом '{skill_dir.name}'")
    if not description:
        errors.append("description не должен быть пустым")
    if len(description) > 1024 or "<" in description or ">" in description:
        errors.append("description превышает лимит или содержит XML-разделители")
    if description and not CYRILLIC_RE.search(description):
        errors.append("description должен быть написан по-русски")
    if description and not any(word in description.lower() for word in ("запускается", "используется", "применяется")):
        errors.append("description должен явно описывать условия активации")
    if len(text.splitlines()) > 500:
        errors.append("SKILL.md превышает 500 строк; подробности следует вынести в references")
    if not body.strip():
        errors.append("тело SKILL.md пустое")
    if not WORKFLOW_RE.search(body):
        errors.append("не найден раздел рабочего алгоритма")
    errors.extend(validate_local_links(skill_file, body))
    if not (skill_dir / "evals" / "README.md").is_file():
        errors.append("отсутствует evals/README.md")
    errors.extend(validate_openai_metadata(skill_dir))
    return errors


def main() -> int:
    if not SKILLS_ROOT.is_dir():
        print("ОШИБКА: каталог skills/ не найден")
        return 1
    folders = sorted(path for path in SKILLS_ROOT.iterdir() if path.is_dir() and not path.name.startswith("."))
    if not folders:
        print("ОШИБКА: нет каталогов навыков")
        return 1
    failed = False
    for folder in folders:
        errors = validate_skill(folder)
        if errors:
            failed = True
            for error in errors:
                print(f"ОШИБКА: {folder.relative_to(ROOT)}: {error}")
        else:
            print(f"OK: {folder.name}")
    if failed:
        return 1
    print(f"Проверено навыков: {len(folders)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
