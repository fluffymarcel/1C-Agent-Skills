---
name: 1c-bsl-development
description: Plan, implement, review, and validate focused changes in the 1C:Enterprise BSL language, including procedures, functions, modules, and client/server execution context. Use when editing or debugging BSL source in a 1C project.
---

# 1C BSL Development

## Purpose

Make the smallest correct BSL change that fits the existing configuration and platform version. This skill covers BSL source code; use a dedicated query-engineering skill for non-trivial 1C query-language work.

## Workflow

### 1. Establish context

- Run or reuse `1c-project-discovery` when project structure, platform version, or local conventions are not known.
- Identify the exact metadata object, module, procedure/function, and caller.
- Determine module type and execution context: client, server, server without context, client/server, privileged, or another applicable context.
- Confirm the target platform version and compatibility mode when they affect syntax or behavior.
- Read nearby code and project-specific rules before proposing a style or refactor.

### 2. Understand behavior before editing

- Trace the call path and relevant data flow.
- Identify public/exported methods, event handlers, form attributes, and external contracts.
- Check whether the operation is synchronous or asynchronous and whether it crosses client/server boundaries.
- Check transaction, locking, rights, and error-handling behavior where relevant.
- Identify existing tests or reproducible steps.

### 3. Make a narrow change

- Preserve existing public interfaces unless the task explicitly requires changing them.
- Keep client-only and server-only work in the correct execution context.
- Use platform APIs that are supported by the verified target version.
- Follow the repository's naming, formatting, localization, and error-handling conventions.
- Avoid unrelated cleanup, broad rewrites, speculative abstractions, and generated changes to unrelated metadata.
- Do not introduce hidden database access or bypass the database-safety policy.

### 4. Validate with available tools

Choose checks appropriate to the change and the installed toolchain:

1. Inspect the diff for scope, syntax, and accidental changes.
2. Run configured formatting or lint checks when available.
3. Use BSL Language Server when available and configured for the repository.
4. Compile or load the affected configuration only in an authorized isolated environment.
5. Run relevant automated or manual tests only when the user/project instructions permit them.

Do not invent command-line flags. Check the installed tool's help or version-matched documentation first.

### 5. Report evidence precisely

Distinguish these states:

- **Inspected:** source and dependencies were read.
- **Static analysis passed:** a named analyzer completed without relevant diagnostics.
- **Compiled:** the target configuration compiled in a stated environment.
- **Runtime tested:** the behavior was executed in a stated test environment.
- **Not verified:** the required tool or environment was unavailable.

Never describe static inspection as compilation or runtime testing.

## BSL-specific review checklist

- Are directives and annotations valid for the target module and platform version?
- Are client/server calls legal for the selected execution context?
- Are exported methods and parameter contracts preserved?
- Are object references, undefined values, empty references, and type checks handled intentionally?
- Are rights and privileged-mode assumptions explicit?
- Are transaction boundaries and locks correct for the business operation?
- Are exceptions handled without hiding failures?
- Are queries parameterized and delegated to the query layer where appropriate?
- Are user-facing strings and metadata names consistent with project localization conventions?

Do not apply every checklist item mechanically. Select the checks relevant to the changed code.

## Stop conditions

Stop before editing if the target object or module is ambiguous, the version-dependent behavior cannot be verified, or the requested change requires an information-base operation that the database-safety policy does not allow.

## References

- Use the official 1C:Developer Network and documentation listed in [the source register](../../docs/source-register.md).
- Use BSL Language Server diagnostics where the installed version supports the project's platform version.
