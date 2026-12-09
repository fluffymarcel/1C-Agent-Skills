# Extension patterns

## Ownership
- Base-owned, borrowed or extension-owned?
- Which attributes/forms/commands/modules are affected?
- Does another extension touch the same object/method?
- Does the base configuration expose a supported extension point?

## Compatibility
- Platform release?
- Base configuration release?
- Compatibility mode?
- Is a method signature version-dependent?
- Can a vendor update change the behavior?

## Verification
- Validate metadata references.
- Build extension with supported tooling.
- Load only into authorized disposable test base.
- Re-export and compare expected diff.
- Exercise client/server behavior.
