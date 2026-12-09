---
name: 1c-validation-testing
description: Selects, runs when authorized, and reports validation for 1C:Enterprise changes, including diff review, BSL Language Server, formatting, metadata checks, configuration compilation, YAxUnit, Vanessa Runner, and UI tests. Use after implementation or when verifying a 1C change.
---

# 1C Validation and Testing

## Principle
Choose the cheapest check that proves the required property, then go deeper only when necessary and authorized. Never describe a weaker check as stronger evidence.

## Workflow
1. Identify changed behavior/files, target version and available toolchain.
2. Respect user/project test policy. Do not run automated tests when prohibited.
3. Inspect full diff: scope, accidental churn, secrets, metadata consistency and unrelated edits.
4. Detect installed tools/versions. Read help/config before assuming flags.
5. Use BSL Language Server diagnostics where configured. Confirm targetVersion and diagnostic rules.
6. Use native EDT/Designer checks for metadata/config integrity where installed.
7. Use YAxUnit for focused unit scenarios when infrastructure exists.
8. Use Vanessa Runner/Vanessa Automation for integration/UI scenarios when installed.
9. Compile/runtime-test only in an authorized isolated environment. Current policy denies live IB operations through this repo.
10. Record command, tool version, exit status, output, scope and skipped checks.

## Evidence ladder

| Level | Proves | Does not prove |
|---|---|---|
| Diff review | Scope and internal consistency inspected | Syntax/behavior |
| Static analysis | Selected diagnostics completed | Compilation/runtime |
| XML structural check | Export parses/is structurally consistent | Platform acceptance |
| Configuration validation | Native tool accepted structure | All runtime paths |
| Compilation | Target config compiled | Business correctness |
| Unit/integration test | Covered cases passed | Untested scenarios |
| UI/runtime scenario | Behavior observed in stated setup | All production conditions |

## Cases
- Analyzer clean, no compile: report static analysis only.
- XML parses: report parse/structural result only.
- UI test skipped: state why and what remains to verify.

## Stop conditions
Stop when tool syntax/version is unknown, analyzer scope is wrong, test needs unauthorized IB access or destructive operation.
