from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from validate_skills import (  # noqa: E402
    check_markdown_links,
    check_readme_skill_catalogues,
    check_skill,
    extract_link_targets,
    visible_markdown_lines,
)


VALID_SKILL = """---
name: sample-skill
description: "Inspects a 1C project. Use before changing an unfamiliar configuration."
---

# Sample

Instructions.
"""


class SkillMetadataTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.skill_dir = self.root / "skills" / "sample-skill"
        self.skill_dir.mkdir(parents=True)
        self.skill_file = self.skill_dir / "SKILL.md"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def validate(self, content: str) -> list[str]:
        self.skill_file.write_text(content, encoding="utf-8")
        errors: list[str] = []
        check_skill(self.skill_file, errors)
        return errors

    def test_valid_skill_frontmatter(self) -> None:
        self.assertEqual(self.validate(VALID_SKILL), [])

    def test_name_must_match_directory(self) -> None:
        errors = self.validate(VALID_SKILL.replace("sample-skill", "another-skill", 1))
        self.assertTrue(any("does not match directory" in item for item in errors))

    def test_consecutive_hyphens_are_rejected(self) -> None:
        errors = self.validate(VALID_SKILL.replace("sample-skill", "sample--skill", 1))
        self.assertTrue(any("invalid skill name" in item for item in errors))

    def test_missing_description_is_rejected(self) -> None:
        content = VALID_SKILL.replace(
            'description: "Inspects a 1C project. Use before changing an unfamiliar configuration."\n',
            "",
        )
        errors = self.validate(content)
        self.assertTrue(any("description" in item for item in errors))

    def test_whitespace_description_is_rejected(self) -> None:
        content = VALID_SKILL.replace(
            'description: "Inspects a 1C project. Use before changing an unfamiliar configuration."',
            'description: "   "',
        )
        errors = self.validate(content)
        self.assertTrue(any("non-empty string description" in item for item in errors))

    def test_malformed_quoted_description_is_rejected(self) -> None:
        content = VALID_SKILL.replace(
            'description: "Inspects a 1C project. Use before changing an unfamiliar configuration."',
            'description: "unterminated',
        )
        errors = self.validate(content)
        self.assertTrue(any("invalid YAML frontmatter" in item for item in errors))

    def test_duplicate_frontmatter_key_is_rejected(self) -> None:
        content = VALID_SKILL.replace(
            'description: "Inspects a 1C project. Use before changing an unfamiliar configuration."',
            'description: "First description."\ndescription: "Second description."',
        )
        errors = self.validate(content)
        self.assertTrue(any("duplicate key" in item for item in errors))

    def test_unknown_frontmatter_field_is_rejected(self) -> None:
        content = VALID_SKILL.replace(
            "description:",
            "owner: unknown\n description:",
        )
        errors = self.validate(content)
        self.assertTrue(any("unsupported frontmatter fields: owner" in item for item in errors))

    def test_optional_spec_fields_and_string_metadata_are_accepted(self) -> None:
        content = """---
name: sample-skill
description: >
  Inspects a 1C project before changing an unfamiliar configuration.
license: MIT
compatibility: Requires Python 3.11+
allowed-tools: "Read Bash"
metadata:
  author: example
  version: "1.0"
---

# Sample

Instructions.
"""
        self.assertEqual(self.validate(content), [])

    def test_non_string_metadata_is_rejected(self) -> None:
        content = """---
name: sample-skill
description: "Inspect a 1C project."
metadata:
  version: 1
---

# Sample

Instructions.
"""
        errors = self.validate(content)
        self.assertTrue(any("only string keys and string values" in item for item in errors))

    def test_compatibility_over_500_characters_is_rejected(self) -> None:
        content = (
            '---\nname: sample-skill\ndescription: "Inspect a 1C project."\ncompatibility: "'
            + "x" * 501
            + '"\n---\n# Sample\n\nInstructions.\n'
        )
        errors = self.validate(content)
        self.assertTrue(any("compatibility exceeds 500 characters" in item for item in errors))

    def test_empty_markdown_body_is_rejected(self) -> None:
        content = '---\nname: sample-skill\ndescription: "Inspects projects before use."\n---\n'
        errors = self.validate(content)
        self.assertTrue(any("instructions after frontmatter are empty" in item for item in errors))

    def test_missing_frontmatter_delimiter_is_rejected(self) -> None:
        errors = self.validate("---\nname: sample-skill\ndescription: example\n")
        self.assertTrue(any("closing delimiter" in item for item in errors))

    def test_frontmatter_must_be_a_mapping(self) -> None:
        errors = self.validate("---\n- name\n- description\n---\n# Sample\n")
        self.assertTrue(any("must be a mapping" in item for item in errors))

    def test_500_line_limit_is_enforced(self) -> None:
        content = VALID_SKILL + "\n".join("line" for _ in range(501))
        errors = self.validate(content)
        self.assertTrue(any("at or below 500 lines" in item for item in errors))


class MarkdownLinkTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.docs = self.root / "docs"
        self.docs.mkdir()
        self.source = self.docs / "guide.md"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_existing_relative_link_with_fragment_passes(self) -> None:
        (self.docs / "next.md").write_text("# Next\n", encoding="utf-8")
        self.source.write_text("[Next](next.md#section)\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertEqual(errors, [])

    def test_broken_relative_link_is_reported(self) -> None:
        self.source.write_text("[Missing](missing.md)\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertTrue(any("broken local link" in item for item in errors))

    def test_external_links_are_ignored(self) -> None:
        self.source.write_text(
            "[Web](https://example.com/page)\n[Mail](mailto:a@example.com)\n",
            encoding="utf-8",
        )
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertEqual(errors, [])

    def test_links_inside_fenced_code_are_ignored(self) -> None:
        self.source.write_text(
            '''Example:

~~~markdown
[not a real link](missing.md)
~~~

[Real](next.md)
''',
            encoding="utf-8",
        )
        (self.docs / "next.md").write_text("# Next\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertEqual(errors, [])

    def test_inline_code_links_are_ignored(self) -> None:
        tick = chr(96)
        self.source.write_text(
            "Use " + tick + "[not a link](missing.md)" + tick + " as an example.\n",
            encoding="utf-8",
        )
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertEqual(errors, [])

    def test_parentheses_in_relative_path_are_supported(self) -> None:
        (self.docs / "guide (old).md").write_text("# Old\n", encoding="utf-8")
        self.source.write_text("[Old](<guide (old).md>)\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertEqual(errors, [])

    def test_path_escaping_repository_root_is_rejected(self) -> None:
        self.source.write_text("[Outside](../../outside.md)\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(self.source, self.root, errors)
        self.assertTrue(any("escapes repository" in item for item in errors))

    def test_link_target_extractor_handles_balanced_parentheses(self) -> None:
        self.assertEqual(
            list(extract_link_targets("[Page](folder/page_(1).md)")),
            ["folder/page_(1).md"],
        )

    def test_fenced_lines_are_removed_before_link_scan(self) -> None:
        lines = list(visible_markdown_lines("before\n~~~md\n[hidden](x.md)\n~~~\nafter"))
        self.assertEqual(lines, ["before", "after"])

    def test_skill_links_must_stay_inside_copied_skill_folder(self) -> None:
        skill_root = self.root / "skills" / "demo-skill"
        skill_root.mkdir(parents=True)
        source = skill_root / "SKILL.md"
        sibling = self.root / "skills" / "other-skill"
        sibling.mkdir()
        (sibling / "SKILL.md").write_text("# Other\n", encoding="utf-8")
        source.write_text("[Other](../other-skill/SKILL.md)\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(source, self.root, errors)
        self.assertTrue(any("standalone Skill links must stay inside" in item for item in errors))

    def test_skill_internal_reference_is_allowed(self) -> None:
        skill_root = self.root / "skills" / "demo-skill"
        reference_dir = skill_root / "references"
        reference_dir.mkdir(parents=True)
        source = skill_root / "SKILL.md"
        (reference_dir / "guide.md").write_text("# Guide\n", encoding="utf-8")
        source.write_text("[Guide](references/guide.md)\n", encoding="utf-8")
        errors: list[str] = []
        check_markdown_links(source, self.root, errors)
        self.assertEqual(errors, [])


class ReadmeCatalogueTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.skill_file = self.root / "skills" / "sample-skill" / "SKILL.md"
        self.skill_file.parent.mkdir(parents=True)
        self.skill_file.write_text(VALID_SKILL, encoding="utf-8")
        link = "[Sample](skills/sample-skill/SKILL.md)"
        for name in ("README.md", "README.uk.md", "README.en.md"):
            (self.root / name).write_text(f"# Skills\n\n{link}\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_all_three_readmes_list_every_skill(self) -> None:
        errors: list[str] = []
        check_readme_skill_catalogues(self.root, [self.skill_file], errors)
        self.assertEqual(errors, [])

    def test_missing_skill_from_one_readme_is_reported(self) -> None:
        (self.root / "README.en.md").write_text("# Skills\n", encoding="utf-8")
        errors: list[str] = []
        check_readme_skill_catalogues(self.root, [self.skill_file], errors)
        self.assertTrue(any("README.en.md: skills missing from catalogue" in item for item in errors))

    def test_duplicate_skill_link_is_reported(self) -> None:
        path = self.root / "README.uk.md"
        link = "[Sample](skills/sample-skill/SKILL.md)"
        path.write_text(f"# Skills\n\n{link}\n{link}\n", encoding="utf-8")
        errors: list[str] = []
        check_readme_skill_catalogues(self.root, [self.skill_file], errors)
        self.assertTrue(any("README.uk.md: duplicate skill links" in item for item in errors))


if __name__ == "__main__":
    unittest.main(verbosity=2)
