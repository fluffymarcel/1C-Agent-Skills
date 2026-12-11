# 1C Agent Skills

Practical Agent Skills for developing, maintaining, and analyzing 1C:Enterprise solutions with Codex, Claude Code, and other compatible agents.

[Русский](README.md) · [Українська](README.uk.md) · [English](README.en.md)

## What is included

The repository separates 1C domain knowledge from the tools an agent may use. A skill defines a workflow; it does not replace the 1C platform, EDT, Designer, a test infobase, or an MCP server.

### Skills

| Area | Skills |
|---|---|
| Discovery and design | [Project discovery](skills/1c-project-discovery/SKILL.md) · [Architecture](skills/1c-architecture-design/SKILL.md) |
| Development | [BSL](skills/1c-bsl-development/SKILL.md) · [Metadata](skills/1c-metadata-engineering/SKILL.md) · [Managed forms](skills/1c-managed-forms/SKILL.md) · [Extensions](skills/1c-extension-engineering/SKILL.md) |
| Accounting and data | [Documents and registers](skills/1c-register-engineering/SKILL.md) · [Queries](skills/1c-query-engineering/SKILL.md) · [DCS reports](skills/1c-dcs-reporting/SKILL.md) · [Data migration](skills/1c-data-migration/SKILL.md) |
| Integrations and platform | [Integrations](skills/1c-integration-engineering/SKILL.md) · [Platform API research](skills/1c-platform-api-research/SKILL.md) |
| Quality and operations | [Testing](skills/1c-validation-testing/SKILL.md) · [Runtime debugging](skills/1c-runtime-debugging/SKILL.md) · [Performance](skills/1c-performance-diagnostics/SKILL.md) · [Project audit](skills/1c-project-audit/SKILL.md) |
| Security and delivery | [Access and security](skills/1c-security-access/SKILL.md) · [Upgrades](skills/1c-upgrade-migration/SKILL.md) · [Release engineering](skills/1c-release-engineering/SKILL.md) |
| Tooling and learning | [Development tools](skills/1c-toolchain-engineering/SKILL.md) · [Socratic Tutor](skills/socratic-tutor/SKILL.md) |

### Project documentation

- [Documentation index](docs/README.md)
- [Install individual Skills in Codex and Claude Code](docs/installation.md)
- [AI agent workflow](docs/agent-workflow.md)
- [Tooling, MCP servers, and analyzers](docs/tooling-landscape.md)
- [Platform and tool compatibility matrix](docs/compatibility-matrix.md)
- [Research, tutorials, and primary sources](docs/research-library.md)
- [Validation and testing](docs/validation-and-testing.md)
- [Security boundaries](docs/security-boundaries.md)
- [Skill authoring and maintenance](docs/skill-authoring.md)
- [Repository audit](docs/audit-2026-12.md)
- [Hands-on tutorials](tutorials/README.md)
- [Manual evaluation scenarios for Skills](evals/README.md)

## Usage

Copy only the skill directory you need into your project:

- Codex: .agents/skills/{skill-name}/
- Claude Code: .claude/skills/{skill-name}/

For example: .agents/skills/1c-bsl-development/SKILL.md.

Skills are standalone Markdown instructions. This repository does not install the 1C platform, EDT, MCP servers, or a test environment, and it does not connect to an infobase by itself. Real operations require separately installed and explicitly authorized tools. See the [tooling landscape](docs/tooling-landscape.md).

## Principles

1. Discover the project before making changes.
2. Verify platform-specific APIs against the target version.
3. Match validation depth to the risk; static analysis is not a runtime test.
4. Keep production data, secrets, and destructive operations behind explicit controls.
5. Report evidence, actual commands, results, and limitations.
6. Keep skills portable and free of mandatory runtime dependencies.

## License status

There is currently no LICENSE file. Public availability on GitHub does not grant permission to copy, redistribute, or commercially use repository contents. Third-party projects are linked for reference; their code and skill text are not copied here. See [LICENSE-DECISION.md](LICENSE-DECISION.md).

The skill and documentation content is currently maintained primarily in Russian.
