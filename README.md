# 1C Agent Skills

An open collection of focused, reusable Agent Skills for 1C:Enterprise engineering.

The project targets **Claude Code, OpenAI Codex, and other agents that support the Agent Skills format**. Its purpose is to help an agent inspect a 1C project, reason about BSL and metadata, use platform tooling deliberately, and verify its work without crossing explicit safety boundaries.

> **Project status: early development.** The first skills are workflow guidance, not a database connector or a security boundary. Do not use this repository as authorization to connect to or modify an information base.

## What is included

- Portable skills authored in English.
- Practical workflows for project discovery, database-safety decisions, and BSL changes.
- Reference material kept outside the main skill instructions and loaded only when needed.
- A small validator for skill metadata and repository structure.
- Evaluation scenarios for safety and behavior.

## First skills

| Skill | Purpose |
|---|---|
| [1c-project-discovery](skills/1c-project-discovery/SKILL.md) | Map an unfamiliar 1C source project before changing it. |
| [1c-database-safety](skills/1c-database-safety/SKILL.md) | Decide whether an information-base operation is allowed; default to deny. |
| [1c-bsl-development](skills/1c-bsl-development/SKILL.md) | Make narrow, version-aware BSL changes and report evidence honestly. |

## Install a skill

The repository keeps one canonical copy of each skill under `skills/`.

Copy the selected skill directory into the host application's discovery directory:

- **Codex:** `.agents/skills/<skill-name>/`
- **Claude Code:** `.claude/skills/<skill-name>/`

For example, copy `skills/1c-project-discovery` into the applicable directory in the project where you want to use it. User-level locations are also supported by the respective applications. See the official [Codex skill documentation](https://developers.openai.com/codex/skills/) and [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

Do not install every skill automatically. Start with the skills relevant to the task and review their contents before enabling them.

## Design principles

1. **Safety before autonomy.** Skills describe workflows; access controls must be enforced by tools, operating-system permissions, database roles, and isolated environments.
2. **Evidence over confidence.** Distinguish source inspection, static analysis, compilation, and runtime verification.
3. **Progressive disclosure.** Keep discovery metadata short, instructions focused, and detailed material in linked references.
4. **Version awareness.** Never assume that syntax, platform behavior, or tooling is identical across 1C platform versions.
5. **Small, composable skills.** One skill should solve one recognizable engineering problem.
6. **No hidden network behavior.** Scripts must explain their inputs, outputs, and network access.

## Repository layout

```text
skills/       Canonical Agent Skills
docs/         Architecture and engineering policies
evals/        Behavior scenarios and evaluation plans
scripts/      Repository validation utilities
.github/      CI workflows
```

## Scope and disclaimer

This project is an independent community resource and is not affiliated with, endorsed by, or sponsored by 1C or its affiliates. Product names are used only to identify the relevant technology.

Users are responsible for complying with applicable laws, license terms, organizational policies, and customer requirements in their jurisdiction. Check the legal status of the specific 1C/BAS product and deployment context before using it.

The repository does not currently include a selected open-source license. Until a license is added, do not assume that the contents may be redistributed or reused. A license decision is an explicit pre-release task.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), and [SECURITY.md](SECURITY.md) before contributing. Skills must be checked against the format validator and must include a clear scope, safe failure behavior, and testable examples.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned skills, tooling, and evaluation milestones.
