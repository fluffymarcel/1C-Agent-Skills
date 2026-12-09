---
name: 1c-form-engineering
description: Designs, inspects, changes, and reviews managed 1C:Enterprise forms, form attributes, commands, event handlers, visibility conditions, and client-server interactions. Use for managed form behavior, UI commands, form lifecycle, or form descriptors.
---

# 1C Managed Form Engineering

Use for managed forms, attributes, commands, event handlers, dynamic lists and user interaction. For general BSL work use `1c-bsl-development`; for reports use `1c-dcs-reporting`.

## Workflow
1. Locate the form, owning metadata object, module, descriptor, commands and related objects.
2. Trace command definition -> form item/action -> handler -> invoked module/service -> data/result -> UI update.
3. Identify role rights separately from UI visibility. Inspect visibility/availability expressions, attributes, functional options and form state.
4. Determine client/server execution context, directives, asynchronous boundaries and lifecycle events.
5. Define a minimal edit; preserve metadata identities; prefer native EDT/Designer workflows.
6. Validate handler/command references, descriptor consistency, type compatibility, rights implications and client/server calls.
7. Use target-version configuration/UI checks only in an authorized isolated environment.
8. Report files/elements changed, call flow, rights assumptions, checks and remaining risks.

## Cases

### Command exists but is invisible
Inspect command definition, form command availability, visibility expressions, rights, functional options and handler conditions. Fix the responsible layer; do not create a duplicate command before proving the existing one is unavailable by design.

### Client event needs server data
Keep UI updates on the client. Put data access in an appropriate server method, pass typed serializable arguments and apply the result only while the form state still matches the request.

### Dynamic list displays missing rows
Inspect list source, query, filters, parameters, selection and user rights. Do not assume the form module alone controls the result.

## Stop conditions
Stop when form representation/version is unknown, command ownership is ambiguous, rights cannot be established, or runtime validation requires unavailable/unauthorized IB access.

## References
See `references/casebook.md`. Database operations remain subject to `1c-database-safety`.
