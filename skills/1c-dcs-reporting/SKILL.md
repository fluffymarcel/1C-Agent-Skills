---
name: 1c-dcs-reporting
description: Engineers 1C:Enterprise reports built with the Data Composition System (СКД/DCS), including schemas, datasets, parameters, fields, resources, groupings, variants, templates, and query interactions. Use when building, debugging, or optimizing a DCS report.
---

# 1C Data Composition System Reporting

## Workflow
1. Identify report type, owner metadata, schema, report module, datasets and source query.
2. Map composition: dataset -> fields/relationships/parameters -> available fields -> defaults -> user variant -> template -> processor -> output.
3. State expected output grain and grouping hierarchy.
4. Inspect fields, resources, calculated fields, parameters, restrictions, relationships and variant settings.
5. Separate query behavior from DCS behavior. DCS totals follow DCS settings; do not duplicate them blindly in query text.
6. Implement the smallest supported change with native Designer/EDT conventions and stable identities.
7. Validate schema references, field availability, parameter types, grouping/resource levels and output template.
8. Use target-version validation and authorized sandbox/runtime report checks where available.
9. Report which layer changed and what evidence proves the result.

## Cases

### Totals are doubled
Trace query grain and aggregation. Determine whether query already aggregates and DCS applies grouping/resources again.

### Report is empty for one user
Inspect report variant, parameters, rights/RLS context, restrictions and query filters. Do not assume query defect is the only cause.

### Field absent from user field selection
Inspect dataset output, aliases, available fields, restrictions and settings. Confirm it is exposed at the correct level.

## Stop conditions
Stop if schema/version or actual variant/parameter set is unavailable, or execution requires unauthorized database access.

## References
Read `references/dcs-workflow.md` for pipeline and debugging detail.
