# Managed forms: casebook

## Visibility is not authorization
A hidden command is UI behavior. Server-side rights remain authoritative.

## Context transfer
Client/server calls must pass values supported by remote invocation. Do not pass UI controls or form item objects as business data.

## Async interaction
Identify how completion is reported and whether current form state can change before the response arrives. Avoid applying stale results.

## Dynamic lists
A dynamic list's query, filters, parameters, selection and commands can be distributed across metadata and form module.

## Manual XML
Form descriptor schemas are version/tool dependent. Compare with an adjacent form exported by the same version; do not invent undocumented nodes.
