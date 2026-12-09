# 1C Agent Skills

Practical skills for Codex, Claude Code, and other agents working with 1C:Enterprise.

[Русский](README.md) · [Українська](README.uk.md) · [English](README.en.md)

## Skills

| Skill | Purpose |
|---|---|
| [Project discovery](skills/1c-project-discovery/SKILL.md) | Identify project format, versions, structure, and available tools |
| [BSL development](skills/1c-bsl-development/SKILL.md) | Locate, change, and verify a BSL module |
| [Queries and registers](skills/1c-query-registers/SKILL.md) | Queries, virtual tables, balances, turnovers, and movements |
| [Metadata, forms, extensions](skills/1c-configuration-engineering/SKILL.md) | Change configuration objects, forms, DCS, and extensions |
| [Integrations and access](skills/1c-integration-security/SKILL.md) | HTTP/OData, contracts, roles, RLS, and secrets |
| [Testing and diagnostics](skills/1c-testing-diagnostics/SKILL.md) | BSL LS, YAxUnit, Vanessa, builds, and troubleshooting |
| [Upgrades](skills/1c-upgrade-migration/SKILL.md) | Platform/configuration upgrades and data migration |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Learning on request |

## Installation

Preview the installation plan:

```bash
python scripts/install_skills.py --agent codex --project . --dry-run
```

Install all skills:

```bash
python scripts/install_skills.py --agent codex --project . --apply
```

Use `--agent claude` for Claude Code. Add `--skill 1c-bsl-development` to select skills; repeat the option for multiple skills. Existing directories are preserved unless `--force` is supplied.

## Scope

This repository contains instructions, not an MCP server or a 1C runtime. Skills use only tools found in the project or configured by the user. They do not connect to an infobase automatically. Runtime checks require a user-designated isolated test environment.

See [practical tutorials](tutorials/README.md) and the [review of inspected projects](docs/research.md).

CI checks skill format, local links, and the installer. It does not prove 1C runtime correctness or model performance.

The repository contains 8 skills. Skill and tutorial content is in Russian; only the README files are translated. The repository license has not yet been selected: [LICENSE-DECISION.md](LICENSE-DECISION.md).
