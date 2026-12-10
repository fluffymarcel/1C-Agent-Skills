# 1C Agent Skills

A compact collection of practical Agent Skills for Codex, Claude Code, and other compatible agents working with 1C:Enterprise and BSL.

[🇷🇺 Russian](README.md) · [🇺🇦 Ukrainian](README.uk.md) · [🇬🇧 English](README.en.md)

## Skills

| Skill | Use when |
|---|---|
| [Project discovery](skills/1c-project-discovery/SKILL.md) | First work in an unfamiliar project |
| [BSL development](skills/1c-bsl-development/SKILL.md) | Procedures, functions, modules, client/server |
| [Query engineering](skills/1c-query-engineering/SKILL.md) | Queries, virtual tables, totals |
| [Metadata engineering](skills/1c-metadata-engineering/SKILL.md) | Configuration objects and structure |
| [Managed forms](skills/1c-managed-forms/SKILL.md) | Forms, commands, attributes, UI |
| [DCS reporting](skills/1c-dcs-reporting/SKILL.md) | Data Composition System reports |
| [Documents and registers](skills/1c-register-engineering/SKILL.md) | Posting, movements, balances, transactions |
| [Extensions](skills/1c-extension-engineering/SKILL.md) | Adopted objects and method interception |
| [Integrations](skills/1c-integration-engineering/SKILL.md) | HTTP, REST, OData, JSON/XML |
| [Access and security](skills/1c-security-access/SKILL.md) | Roles, permissions, RLS |
| [Performance](skills/1c-performance-diagnostics/SKILL.md) | Slow queries, locks, tech log |
| [Testing](skills/1c-validation-testing/SKILL.md) | Static analysis, builds, YAxUnit, UI |
| [Project audit](skills/1c-project-audit/SKILL.md) | Explicit read-only audit |
| [Upgrades and migrations](skills/1c-upgrade-migration/SKILL.md) | Platform/configuration versions and data |
| [Architecture](skills/1c-architecture-design/SKILL.md) | New subsystems or major refactoring |
| [Development tools](skills/1c-toolchain-engineering/SKILL.md) | EDT, Designer, ibcmd, BSL LS, CI |
| [Engineering workflow](skills/1c-engineering-workflow/SKILL.md) | Non-trivial tasks with staged verification |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Only when the user asks to learn |

Do not load the whole collection for every task. Start with one relevant Skill; add another only when the task crosses domains. Shared evidence rules: [EVIDENCE.md](EVIDENCE.md).

## Install
- Codex: `.agents/skills/<skill-name>/SKILL.md`
- Claude Code: `.claude/skills/<skill-name>/SKILL.md`

For other agents, check their own skill-discovery documentation.

## Principles
- Markdown Skills only. No required MCP servers, runtimes or installers.
- A tool is available only after its installation/connection is verified.
- Verify unknown 1C APIs against the target platform version or project source.
- Missing reports, undiscovered tests or unavailable indexes are not a pass.
- Never alter a working infobase or production without explicit authorization.

Validate with `python scripts/validate_skills.py`. Regression cases: [evals/README.md](evals/README.md).
