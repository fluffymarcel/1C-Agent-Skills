---
name: 1c-query-engineering
description: Designs, explains, reviews, and optimizes the 1C:Enterprise query language, including virtual tables, joins, tabular sections, parameters, unions, aggregation, period boundaries, and query use in reports. Use for 1C query text, not direct DBMS SQL.
---

# 1C Query Engineering

## Workflow
1. Identify query owner: BSL module, report/DCS dataset, data processor or background job.
2. Inspect actual metadata/types for all sources and fields. Never guess names or physical DBMS table structures.
3. Define output contract: row grain, fields/types, filters, period boundaries, grouping, duplicates, missing references and expected totals.
4. Select sources and joins based on row-preservation semantics. Check one-to-many relationships and tabular-section granularity before adding joins.
5. Use virtual tables where semantics fit. Inspect parameters and period boundaries; do not emulate a virtual table with raw register records without evidence.
6. Use typed query parameters; never concatenate user text into query source.
7. Verify UNION compatibility, grouping, empty references, dates/time and ordering.
8. If query belongs to DCS, separate query behavior from DCS grouping/resources/settings. DCS totals follow DCS settings; do not duplicate them blindly.
9. Validate statically against metadata and target-version Designer help. Query execution against an information base is denied in this release.

## Cases

### Join introduces duplicate rows
A document with multiple tabular-section lines becomes N rows after joining. Clarify output grain, then aggregate or intentionally change output shape. Never hide duplicates with arbitrary DISTINCT.

### End-of-day balance
Inspect the actual accumulation register and virtual-table parameters. Confirm whether task asks for balance at period end or movement during a period.

### SQL Server conversion
Translate intent into 1C query language using 1C metadata. Do not paste SQL Server physical tables/TOP/ISNULL/GETDATE into a 1C Query object.

### DCS total
Check whether grouping/resources/totals belong to DCS. Do not add query totals simply because a user asks for report subtotals.

## Output
For substantive changes report sources, row grain, joins, parameters, period semantics, aggregate layer, duplicate risk and verification.

## Stop conditions
Stop when metadata/business semantics cannot be established, target version affects syntax, or query execution requires unauthorized IB access.

## References
Use [DCS skill](../1c-dcs-reporting/SKILL.md) when part of DCS report.
