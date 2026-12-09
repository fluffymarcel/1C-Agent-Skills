---
name: 1c-bsl-development
description: Implements, repairs, explains, and reviews 1C:Enterprise BSL procedures, functions, modules, client-server behavior, transactions, error handling, and platform API usage. Use when changing or debugging BSL source code.
---

# 1C BSL Development

## Workflow
1. Establish project representation, target platform and compatibility mode. Use `1c-project-discovery` when unknown.
2. Locate exact metadata object/module/procedure and callers. Read adjacent implementation and local conventions.
3. Determine module context: client, server, server without context, client/server, manager/object/form/common module and relevant directives.
4. Trace inputs, return values, side effects, rights, transactions, locks, exceptions and public/exported contracts.
5. Define expected behavior and a narrow patch. Avoid unrelated refactors/speculative abstractions.
6. Implement using APIs verified for target version and actual project context.
7. Review type assumptions, undefined/empty references, execution context, async calls, logging and localization.
8. Validate using installed tools: diff review, BSL LS diagnostics, formatting if requested, compile/config validation and authorized tests.
9. Report exactly what was inspected, statically analyzed, compiled and runtime-tested.

## Cases

### Client/server call
A form button must refresh balances. Inspect handler and call path; keep UI changes on client; data retrieval in appropriate server procedure; pass typed/serializable arguments; verify async completion and current form state.

### Empty reference vs undefined
Establish declared type and caller behavior. Distinguish undefined from typed empty reference where business semantics require it. Include tests for both.

### Silent exception
Trace transaction/business outcome and partial effects. Preserve useful diagnostics. Do not claim success after a failed operation.

## Review checklist
- Are directives valid for module and target version?
- Are client/server API calls placed correctly?
- Are contracts and exports preserved?
- Are values typed and empty states intentional?
- Are rights, privileged mode, transactions and locks explicit?
- Are exceptions observable without secret leakage?
- Is external input validated?
- Does code follow project conventions?

## Verification
Diff review != static analysis != compile != runtime test. Name tool/version and report failures/skips honestly.

## Stop conditions
Stop when module context/version materially affects behavior but is unknown, contract is unclear, or an operation requires database access denied by policy.
