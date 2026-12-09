---
name: 1c-validation-testing
description: Choose and perform appropriate validation for 1C:Enterprise source changes, including BSL static analysis, formatting, configuration checks, compilation, and tests. Use after code or metadata changes, or when asked to assess whether a 1C change is verified.
---

# 1C Validation and Testing

## Purpose

Select the least expensive checks that provide meaningful evidence, then describe exactly what they prove. A clean static-analysis result is not proof that a configuration compiles or behaves correctly at runtime.

## Workflow

### 1. Establish the validation target

- Identify changed files and the behavior they are intended to affect.
- Confirm the platform version, configuration compatibility mode, and source representation where relevant.
- Read project instructions for the required test strategy.
- Check which tools are actually installed and which versions are available.
- Respect the user's and project's test-execution policy. Do not launch automated tests when they have not been authorized.

### 2. Inspect the change first

- Review the complete diff for unintended edits, generated-file churn, secrets, and unrelated metadata changes.
- Check that changed code and metadata are internally consistent.
- Identify the most relevant analyzer rules and existing tests.
- Do not run a formatter over the whole repository unless requested; formatting can change files outside the intended scope.

### 3. Use BSL Language Server when available

BSL Language Server provides diagnostics and formatting capabilities. Its command-line interface exposes command families such as analyze, format, and version.

- Start with the installed tool's --help output. Do not assume that options are identical across releases.
- Confirm the source directory and configuration path before analysis.
- Use a workspace configuration that matches the target platform version when supported. The BSL Language Server configuration supports a targetVersion setting for compatibility diagnostics.
- Check whether the workspace configuration enables the diagnostics relevant to the task. Some diagnostics may be disabled by default.
- Treat the analyzer's exit code and diagnostic output as evidence for that tool and configuration only.

Example discovery command (after confirming the JAR path):

    java -jar /path/to/bsl-language-server.jar --help

Do not copy a command with guessed flags into a production workflow. Read the installed version's help before invoking analyze or format.

### 4. Select deeper checks only when authorized

Depending on change type and the available project setup:

- run focused unit or integration tests;
- validate an EDT project using its supported workflow;
- compile or validate the configuration in a controlled development environment;
- run Vanessa Runner scenarios when installed and configured;
- execute a manual scenario in an isolated test environment.

Information-base execution is denied by the current repository database-safety policy because no reviewed adapter is included. Do not bypass that policy by launching a separate tool manually.

### 5. Report evidence in layers

Use only the strongest level actually completed:

| Level | Evidence | Does not prove |
|---|---|---|
| Diff review | Changed files and surrounding code were inspected | Syntax or runtime correctness |
| Static analysis | Named analyzer ran with a stated configuration | Compilation or business correctness |
| Formatting | Formatter ran and resulting diff was reviewed | Semantic correctness |
| Configuration validation | Native tool validated the configuration | Runtime behavior with real data |
| Compilation | Target configuration compiled in a stated environment | All runtime paths work |
| Runtime test | A scenario ran in a stated isolated environment | Untested scenarios are correct |

Record the tool version, target platform version, command/workflow, result, and any skipped checks.

## Stop conditions

Do not claim success when the tool did not run, returned an error, analyzed the wrong source root, or used an unknown target version. Stop if validation would require an unauthorized database connection or destructive operation.

## References

- See BSL Language Server documentation.
- See the repository source register for command-line and configuration references.
