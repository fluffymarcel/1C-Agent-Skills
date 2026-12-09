---
name: 1c-metadata-workflow
description: Inspects, plans, changes, and validates 1C:Enterprise metadata, including catalogs, documents, registers, modules, forms, reports, common modules, subsystems, roles, templates, and exported XML or EDT source. Use for configuration structure or metadata changes.
---

# 1C Metadata Workflow

## Workflow
1. Identify representation: Designer export, EDT project, extension, EPF/ERF or mixed repo.
2. Locate exact object and parent hierarchy. Inspect descriptor, child objects, modules, forms, commands, templates and dependencies.
3. Establish ownership: base, borrowed or extension-owned. Check support state and extension mechanisms.
4. Define behavior, not just requested file edits. Plan affected objects, UUIDs, references, rights, subsystem visibility, localization and data consequences.
5. Choose native EDT/Designer/generation workflow. Avoid manually constructing undocumented XML.
6. Preserve stable identifiers and descriptor relationships unless migration/recreation is part of the task.
7. Make smallest coherent edit. Avoid unrelated serialization churn.
8. Validate references, parent/child consistency, types, names, module/form/command links and rights implications.
9. Run native validation/build/round-trip only in an authorized isolated environment; XML parse alone is not platform validation.
10. Report metadata changed, identities preserved/changed, dependencies, verification and migration risks.

## Cases

### Add a catalog attribute
Check type, requiredness, default/empty values, forms, modules, exchange, roles and compatibility. Do not merely insert one XML node.

### Remove an object
Search references in modules, forms, roles, queries, extensions, reports and integration contracts. Identify data migration consequences before deletion.

### Vendor object change
Prefer extension-compatible mechanism for supported configuration. Do not silently disable support.

## Stop conditions
Stop when target or representation is ambiguous, identity/reference impact cannot be established, or removal implies unplanned migration.

## References
Use `1c-extension-engineering` for extension behavior and `1c-form-engineering` for form descriptors.
