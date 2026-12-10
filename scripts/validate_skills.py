#!/usr/bin/env python3
"""Validate Agent Skills frontmatter, folder names and local documentation links."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED = {"name", "description"}

def parse_frontmatter(text: str, rel: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{rel}: missing frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"{rel}: unterminated frontmatter") from exc
    result = {}
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"{rel}: invalid line {line!r}")
        key, value = line.split(":", 1)
        result[key.strip()] = value.strip().strip('"').strip("'")
    missing = REQUIRED - result.keys()
    if missing:
        raise ValueError(f"{rel}: missing fields {sorted(missing)}")
    return result

def main() -> int:
    errors, seen = [], set()
    skill_files = sorted(SKILLS.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("no skills found")
    for path in skill_files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
            meta = parse_frontmatter(text, rel)
            if not NAME_RE.fullmatch(meta["name"]) or meta["name"] != path.parent.name:
                errors.append(f"{rel}: invalid name or folder mismatch")
            if meta["name"] in seen:
                errors.append(f"{rel}: duplicate skill name")
            seen.add(meta["name"])
            if len(meta["description"]) < 24 or len(text.split("---", 2)[-1].strip()) < 80:
                errors.append(f"{rel}: description/body too short")
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(str(exc))

    docs = [ROOT / p for p in (
        "README.md", "README.uk.md", "README.en.md",
        "EVIDENCE.md", "SOURCES.md", "evals/README.md"
    )]
    for doc in docs:
        if not doc.exists():
            errors.append(f"missing {doc.relative_to(ROOT)}")
            continue
        body = doc.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", body):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            local_path = (doc.parent / target.split("#", 1)[0]).resolve()
            if not local_path.exists():
                errors.append(f"{doc.relative_to(ROOT)}: broken link {target}")

    if errors:
        print("FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: {len(skill_files)} skills; frontmatter, names and links valid")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
