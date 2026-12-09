# Roadmap

A skill is not complete because its Markdown file exists. It needs a clear scope, safe failure behavior, authoritative references, and evaluation scenarios.

## Phase 0 - Repository foundation

- [x] Establish repository purpose and English technical documentation.
- [x] Adopt the portable Agent Skills directory format.
- [x] Add project-discovery, database-safety, and BSL-development skills.
- [x] Add query-engineering, metadata-workflow, and validation-testing skills.
- [x] Add repository validation and initial safety/engineering scenarios.
- [ ] Select and add an open-source license.
- [ ] Validate installation in current Claude Code and Codex releases.

## Phase 1 - Core engineering skills

- [x] 1C query-language engineering.
- [x] Metadata and configuration workflow.
- [ ] Managed forms and command interfaces.
- [ ] Data composition system (СКД / DCS).
- [ ] Debugging and diagnostics.
- [ ] Performance analysis and optimization.
- [ ] Integrations and HTTP services.
- [ ] Static analysis and code review.

## Phase 2 - Tooling

- [ ] Document a tested Windows-first local toolchain.
- [ ] Define and test BSL Language Server configuration for supported target versions.
- [ ] Evaluate Vanessa Runner and other automation tools.
- [ ] Define a versioned local project descriptor.
- [ ] Design an install/update workflow for Codex and Claude Code.

## Phase 3 - Database operations

- [ ] Specify an external database registry schema.
- [ ] Design a deny-by-default adapter with operation-level permissions.
- [ ] Add read-only sandbox access with least-privilege identities.
- [ ] Add sandbox write workflows with explicit approval and snapshot/rollback.
- [ ] Add audit logs and adversarial safety evaluations.
- [ ] Keep production operations out of scope.

## Phase 4 - Quality and distribution

- [ ] Add automated behavioral evaluations for supported agents.
- [ ] Measure token/context cost alongside task quality.
- [ ] Publish compatibility notes for tested agent and platform versions.
- [ ] Add release packaging and checksums.
- [ ] Consider a plugin package after standalone skills are stable.

## Release criteria

A skill may be marked stable only when:

1. its format is valid;
2. its use and non-use cases are explicit;
3. supported platform/tool versions are documented;
4. normal and failure paths have evaluation scenarios;
5. its behavior has been checked in at least one supported agent;
6. safety claims are enforced by tools where necessary, not only by prose.
