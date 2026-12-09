---
name: 1c-metadata-workflow
description: Inspect, plan, review, and make focused changes to 1C:Enterprise configuration metadata, including catalogs, documents, registers, reports, data processors, common modules, forms, and extensions. Use when a task changes the configuration model or exported metadata files.
---

# 1C Metadata Workflow

## Purpose

Change the smallest relevant part of a 1C configuration while preserving its metadata identity, object relationships, project conventions, and compatibility constraints.

## Workflow

### 1. Discover the representation

Identify whether the project is:

- a Designer file-based configuration export;
- an EDT project;
- an extension;
- an external data processor or report;
- a mixed source/build repository.

Do not assume that metadata file paths or XML layouts are universal. Determine the representation and platform/tool version from project evidence.

### 2. Identify the target object

- Resolve the exact metadata object and its parent hierarchy.
- Inspect its metadata descriptor, child objects, modules, forms, commands, templates, and related objects as relevant.
- Identify references from other objects and public interfaces that may depend on it.
- Check whether the object belongs to a vendor-supported configuration or an extension.
- Identify the required application behavior, not just the requested file edit.

### 3. Plan the metadata change

Write a concise change plan before editing:

- objects to add, change, or remove;
- attributes, dimensions, resources, tabular sections, forms, and commands affected;
- references and dependent modules;
- compatibility and rights implications;
- migration or data-impact considerations;
- validation required.

Do not create metadata objects merely because a task mentions a field or screen. Confirm the correct metadata type and ownership first.

### 4. Edit using the project's native workflow

- Prefer the project's established EDT, Designer, or generation workflow.
- Preserve stable metadata identifiers and required descriptor relationships.
- Follow existing naming, synonym, comment, localization, and object-order conventions.
- Avoid hand-editing generated XML when a native tool can perform the same operation safely.
- If a manual text edit is necessary, compare it with neighboring object descriptors and inspect the complete diff.
- Avoid unrelated metadata reserialization or version-control noise.
- Do not remove or rename objects without checking references and data consequences.

### 5. Validate structure and behavior

- Confirm that every referenced module, form, command, template, and metadata object exists.
- Check object names, types, ownership, and references.
- Inspect rights, functional options, subsystems, and localization where relevant.
- Use the native platform/EDT validation or configuration build workflow only in an approved isolated environment.
- Do not update or convert an information base under the current repository policy; no database adapter is available.
- Distinguish XML consistency checks from platform validation and runtime verification.

### 6. Report the result

Summarize metadata objects changed, object relationships affected, stable identifiers preserved or intentionally changed, source files changed, validation performed and not performed, and unresolved compatibility/migration/runtime risks.

## Stop conditions

Stop before editing when the configuration representation is unclear, object identity is ambiguous, a vendor-supported object cannot be safely extended, the requested change implies destructive data migration, or the required platform validation would require an unavailable/unauthorized information base.

## References

See official configuration requirements in the repository source register and the architecture/discovery workflow. Use the native tool's documentation for the exact project representation and version.
