# 1C Agent Skills

A small collection of practical Agent Skills for 1C:Enterprise development with Codex, Claude Code, and other compatible agents.

[🇷🇺 Русский](README.md) · [🇺🇦 Українська](README.uk.md) · [🇬🇧 English](README.en.md)

## Skills

| Skill | Purpose |
|---|---|
| [Project discovery](skills/1c-project-discovery/SKILL.md) | Understand an existing 1C configuration |
| [BSL development](skills/1c-bsl-development/SKILL.md) | Write and modify BSL modules |
| [Query engineering](skills/1c-query-engineering/SKILL.md) | Design and debug 1C queries |
| [Metadata engineering](skills/1c-metadata-engineering/SKILL.md) | Create and modify configuration objects |
| [Managed forms](skills/1c-managed-forms/SKILL.md) | Work with forms, commands, and events |
| [DCS reporting](skills/1c-dcs-reporting/SKILL.md) | Build Data Composition System reports |
| [Documents and registers](skills/1c-register-engineering/SKILL.md) | Posting, movements, and balances |
| [Extensions](skills/1c-extension-engineering/SKILL.md) | Customize standard configurations through extensions |
| [Integrations](skills/1c-integration-engineering/SKILL.md) | Build data exchange and HTTP integrations |
| [Access and security](skills/1c-security-access/SKILL.md) | Roles, permissions, RLS, and privileged mode |
| [Performance](skills/1c-performance-diagnostics/SKILL.md) | Diagnose slow operations and locks |
| [Testing](skills/1c-validation-testing/SKILL.md) | BSL LS, YAxUnit, Vanessa, and builds |
| [Project audit](skills/1c-project-audit/SKILL.md) | Find defects and technical risks |
| [Upgrades and migrations](skills/1c-upgrade-migration/SKILL.md) | Plan platform upgrades and migrations |
| [Architecture](skills/1c-architecture-design/SKILL.md) | Design subsystems and boundaries |
| [Development tools](skills/1c-toolchain-engineering/SKILL.md) | EDT, Designer, and community tools |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Learn 1C development through practical tasks |

## Usage

Copy the skill folder you need into your project:

- Codex: `.agents/skills/`
- Claude Code: `.claude/skills/`

Each skill is standalone. You do not need to install the whole collection.

## Approach

Markdown skills only. No required MCP servers, custom runtimes, installers, or extra dependencies.
