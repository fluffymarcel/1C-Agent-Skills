---
name: 1c-project-discovery
description: Maps an unfamiliar 1C:Enterprise repository, configuration export, EDT project, extension, or external report before changes. Use when project structure, platform version, metadata ownership, dependencies, or available tooling are unclear.
---

# 1C Project Discovery

## When to use
At the start of an unfamiliar 1C repository task, or when target object/version/toolchain is not established. Do not re-run full discovery for an already mapped task unless important context changed.

## Workflow
1. **Protect workspace.** Identify repository root, branch and dirty state. Read AGENTS.md/CLAUDE.md/project instructions. Preserve user changes.
2. **Classify representation.** Determine Designer file export, EDT project, extension, EPF/ERF source, scripts or mixed repo. Use actual files, not guessed paths.
3. **Establish versions.** Separate installed platform, target runtime, configuration compatibility mode and configuration product/release. Record evidence for each.
4. **Map requested object.** Find metadata descriptor, modules, forms, commands, templates, callers and references. Follow only dependencies needed for the task.
5. **Discover toolchain.** Check actual availability/version of Designer CLI, EDT, BSL Language Server, Vanessa Runner, YAxUnit, OneScript, project scripts and CI. Docs do not prove installation.
6. **Learn local conventions.** Inspect adjacent modules/objects for naming, localization, error handling, rights, transactions and tests.
7. **Report a compact project map** with facts, assumptions and unknowns separated.

## Output
```text
Repository/source representation:
Target object and scope:
Installed platform:
Target platform:
Compatibility mode:
Configuration/product version:
Relevant metadata and modules:
Callers/dependencies:
Available tools and versions:
Local conventions:
Dirty files/user changes:
Unknowns/risks:
Recommended next action:
```

## Cases

### Unknown configuration export
Input: repository contains `Documents/Invoice/Ext/ObjectModule.bsl`, metadata XML, forms and a configuration descriptor.
Correct: identify format and descriptor, confirm ownership, inspect adjacent modules/forms.
Incorrect: assume EDT or invent a universal XML path.

### Version mismatch
Input: docs mention 8.3.24, local install 8.3.27, compatibility mode 8.3.20.
Correct: keep installed platform, target runtime and compatibility mode distinct.
Incorrect: report one generic “version 8.3.27”.

### Dirty worktree
Input: user edits already exist in the target module.
Correct: preserve diff and avoid overwrite; report conflict.
Incorrect: reset, stash, discard or replace user changes.

## Stop conditions
Stop when target object is ambiguous, project rules conflict, relevant platform version is unknown, or changes could overwrite dirty work.

## References
Use [source register](../../docs/source-register.md). Keep database operations under `1c-database-safety`.
