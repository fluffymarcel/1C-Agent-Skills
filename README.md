# 1C Agent Skills

An open collection of focused, reusable Agent Skills for 1C:Enterprise engineering.

The project targets Claude Code, OpenAI Codex, and other agents that support the Agent Skills format. It helps agents inspect 1C projects, work with BSL and metadata, reason about query-language tasks, use platform tooling deliberately, and verify results without crossing explicit safety boundaries.

> Project status: early development. Skills are workflow guidance, not a database connector or a security boundary. The initial release does not authorize agents to connect to or modify an information base.

## Included skills

| Skill | Purpose |
|---|---|
| [1c-project-discovery](skills/1c-project-discovery/SKILL.md) | Map an unfamiliar 1C source project before changing it. |
| [1c-database-safety](skills/1c-database-safety/SKILL.md) | Assess information-base requests and default to deny. |
| [1c-bsl-development](skills/1c-bsl-development/SKILL.md) | Make narrow, version-aware BSL changes. |
| [1c-query-engineering](skills/1c-query-engineering/SKILL.md) | Design and review queries using 1C query-language semantics. |
| [1c-metadata-workflow](skills/1c-metadata-workflow/SKILL.md) | Inspect and change configuration metadata without blind XML edits. |
| [1c-validation-testing](skills/1c-validation-testing/SKILL.md) | Select and report static, build, and runtime checks accurately. |

## Install a skill

The repository keeps one canonical copy of each skill under skills/.

Copy the selected skill directory into the host application's discovery directory:

- Codex: .agents/skills/<skill-name>/
- Claude Code: .claude/skills/<skill-name>/

For example, copy skills/1c-project-discovery into the applicable directory in the project where you want to use it. User-level locations are also supported by the respective applications. See the official [Codex skill documentation](https://developers.openai.com/codex/skills/) and [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

Install only the skills relevant to the current task. Review a skill before enabling it.

## Design principles

1. Safety before autonomy. Access controls must be enforced by tools, operating-system permissions, database roles, and isolated environments - not by prompt text alone.
2. Evidence over confidence. Distinguish source inspection, static analysis, formatting, compilation, and runtime verification.
3. Progressive disclosure. Keep discovery metadata short, instructions focused, and detailed material in linked references.
4. Version awareness. Never assume syntax, platform behavior, or tooling is identical across 1C platform versions.
5. Small, composable skills. One skill should solve one recognizable engineering problem.
6. No hidden network behavior. Scripts must explain their inputs, outputs, and network access.

## Repository layout

    skills/       Canonical Agent Skills
    docs/         Architecture, source register, and engineering policies
    evals/        Behavioral scenarios and evaluation plans
    scripts/      Repository validation utilities
    .github/      CI workflows

## Scope and disclaimer

This project is an independent community resource and is not affiliated with, endorsed by, or sponsored by 1C or its affiliates. Product names are used only to identify the relevant technology.

Users are responsible for complying with applicable laws, license terms, organizational policies, and customer requirements in their jurisdiction. Check the legal status of the specific 1C/BAS product and deployment context before using it.

The repository does not currently include a selected open-source license. Until a license is added, do not assume that the contents may be redistributed or reused. A license decision is an explicit pre-release task.

## Contributing

Read CONTRIBUTING.md, AGENTS.md, and SECURITY.md before contributing. Skills must pass the format validator and include a clear scope, safe failure behavior, and testable examples.

## Roadmap

See ROADMAP.md for planned skills, tooling, and evaluation milestones.
