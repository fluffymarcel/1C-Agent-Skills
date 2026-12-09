# 1C Agent Skills

<div align="center">

**Practical AI-agent skills for 1C:Enterprise development and engineering**

[🇷🇺 Русский](README.md) · [🇺🇦 Українська](README.uk.md) · [🇬🇧 English](README.en.md)

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-portable-6C5CE7?style=for-the-badge)](https://agentskills.io/)
[![Codex](https://img.shields.io/badge/OpenAI-Codex-111827?style=for-the-badge&logo=openai&logoColor=white)](https://developers.openai.com/codex/skills/)
[![Claude Code](https://img.shields.io/badge/Anthropic-Claude%20Code-D97757?style=for-the-badge)](https://code.claude.com/docs/en/skills)
[![1C](https://img.shields.io/badge/Platform-1C%3AEnterprise-1F6F50?style=for-the-badge)](https://1c-dn.com/)

*A library of practical workflows, checks, and learning materials for AI agents.*

</div>

---

## About

**1C Agent Skills** is an independent library of specialized skills for Claude Code, OpenAI Codex, and other agents supporting the Agent Skills format.

The goal is to help agents work with real 1C projects: locate metadata, understand BSL execution context, account for permissions, validate changes, and report exactly what has been verified. Agents should rely on source files, metadata, target platform versions, and actually available tools rather than inventing APIs or platform behavior.

## Skill catalog

### Discovery and architecture
- [Project discovery](skills/1c-project-discovery/SKILL.md) - project structure, versions, dependencies, and tooling.
- [Project audit](skills/1c-project-audit/SKILL.md) - evidence-based findings and risk prioritization.
- [Architecture design](skills/1c-architecture-design/SKILL.md) - subsystem boundaries, modules, and dependencies.
- [Upgrades and migrations](skills/1c-upgrade-migration/SKILL.md) - configuration upgrades and data transformations.

### Development
- [BSL development](skills/1c-bsl-development/SKILL.md)
- [Metadata workflow](skills/1c-metadata-workflow/SKILL.md)
- [1C query engineering](skills/1c-query-engineering/SKILL.md)
- [Documents and registers](skills/1c-register-engineering/SKILL.md)
- [Managed forms](skills/1c-form-engineering/SKILL.md)
- [DCS reporting](skills/1c-dcs-reporting/SKILL.md)
- [Configuration extensions](skills/1c-extension-engineering/SKILL.md)

### Integrations, security, and quality
- [Integrations](skills/1c-integration-engineering/SKILL.md)
- [Access control and security](skills/1c-security-access/SKILL.md)
- [Information-base safety](skills/1c-database-safety/SKILL.md)
- [Performance diagnostics](skills/1c-performance-diagnostics/SKILL.md)
- [Validation and testing](skills/1c-validation-testing/SKILL.md)
- [Development toolchain](skills/1c-toolchain-engineering/SKILL.md)

### Learning
- [Socratic Tutor](skills/socratic-tutor/SKILL.md) - learning through questions, hints, and practice.

There are **18 focused skills**. Select the narrowest skill for the task. Project audits should not run for every routine code change, and the tutor should not turn engineering work into an exam.

## Installation

| Agent | Project skill directory |
|---|---|
| OpenAI Codex | `.agents/skills/<name>/` |
| Claude Code | `.claude/skills/<name>/` |

Copy the entire skill directory, including references and scripts when present.

Preview the installation plan:

```bash
python scripts/install_skills.py --agent codex --project . --dry-run
python scripts/install_skills.py --agent claude --project . --dry-run
```

Apply after reviewing the plan:

```bash
python scripts/install_skills.py --agent codex --project . --apply
python scripts/install_skills.py --agent claude --project . --apply
```

Existing local skill directories are preserved unless `--force` is explicitly supplied.

## Information-base safety

A reviewed information-base adapter is not included. In the current version, skills do not connect to information bases, execute queries against a connected database, or modify business data. Source files, exported XML metadata, synthetic fixtures, and sanitized logs can be inspected.

Future test-base access requires a registered target, independent target verification, least privilege, operation allowlists, auditing, and isolation.

## Tutorials

Thirteen learning modules are available in [tutorials/README.md](tutorials/README.md), from the metadata model, BSL, and queries to DCS, extensions, integrations, performance, migrations, and architecture.

[Socratic-Tutor.md](Socratic-Tutor.md) defines the teaching method: one diagnostic question, a small 1C example, progressive hints, a transfer exercise, and a direct explanation whenever the learner requests one.

## Tool ecosystem

- [BSL Language Server](https://github.com/1c-syntax/bsl-language-server)
- [1C:EDT](https://edt.1c.ru/)
- [YAxUnit](https://github.com/1c-syntax/yaxunit)
- [Vanessa Automation](https://github.com/Pr-Mex/vanessa-automation)
- [Vanessa Runner](https://github.com/vanessa-runner/vanessa-runner)
- [OneScript](https://oscript.io/)
- [Gitsync](https://github.com/oscript-library/gitsync)

No tool is assumed to be installed. Availability and version must be checked first.

## Repository checks

```bash
python scripts/validate_skills.py
python scripts/check_links.py
python scripts/test_installer.py
```

GitHub Actions runs these checks automatically. They validate the format, local links, and installer behavior; they do **not** prove that Codex or Claude solves real tasks on an installed 1C platform. That requires separate paired agent evaluations.

## Documentation
- [Skill selection matrix](docs/skill-matrix.md)
- [Skill authoring method](docs/skill-authoring.md)
- [Architecture](docs/architecture.md)
- [Information-base safety](docs/database-safety-model.md)
- [Ecosystem review](docs/ecosystem-review.md)
- [Sources](docs/source-register.md)
- [Evaluation method](evals/README.md)
- [Development roadmap](ROADMAP.md)

This is an independent community project and is not affiliated with 1C, OpenAI, or Anthropic. The repository owner must choose a license before a public release.
