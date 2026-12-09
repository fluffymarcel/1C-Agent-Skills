---
name: 1c-extension-engineering
description: Designs, reviews, and changes 1C:Enterprise configuration extensions (CFE), including borrowed objects, extension-owned metadata, method interception, compatibility, and conflict analysis. Use when a task modifies or diagnoses an extension rather than the base configuration.
---

# 1C Extension Engineering

## Workflow
1. Establish base configuration, extension list, platform version, compatibility mode and source representation.
2. Identify ownership: base-owned, borrowed or extension-owned.
3. Inspect support state and available extension mechanisms. Determine whether the requirement can be met without editing vendor configuration.
4. Trace borrowed metadata, properties, form changes, module additions, method interception, precedence and dependencies.
5. Confirm signatures and behavior in the exact base version. Never infer signatures from another release.
6. Define compatibility assumptions and expected behavior with/without the extension.
7. Make a minimal change preserving identity and ownership.
8. Validate metadata/references; use native build/load/round-trip only in an authorized test environment.
9. Report base/extension version, affected objects, supportability, conflicts and tests.

## Cases

### Add behavior to vendor method
Check whether the method supports interception, verify actual signature and target release, then select a supported extension mechanism. Avoid direct vendor edits unless requested and consequences are explicit.

### Borrowed object misses a property
Check borrowing, object type, extension ownership and compatibility. Do not recreate the object with a new identity just to preserve its visible name.

### Two extensions conflict
Identify shared objects/methods, precedence and version dependence. No runtime claim without a target build and scenario.

## Stop conditions
Stop when base version is unknown, target signature cannot be confirmed, or support/data impact is unclear.

## References
See `references/extension-patterns.md`.
