---
name: 1c-query-engineering
description: Design, inspect, explain, and optimize queries written in the 1C:Enterprise query language, including joins, virtual tables, parameters, grouping, and query use in reports. Use when changing or reviewing 1C query text, not for direct SQL against the database server.
---

# 1C Query Engineering

## Purpose

Produce correct, maintainable queries using the 1C:Enterprise query language and the actual metadata model. The 1C query language is SQL-based but includes platform-specific semantics; do not treat it as interchangeable with a database vendor's SQL dialect.

## Workflow

### 1. Establish context

- Identify the query owner: BSL module, report, data composition schema, scheduled task, or another metadata object.
- Identify the target platform and configuration compatibility versions when available.
- Inspect the metadata objects referenced by the query. Confirm field names, types, reference relationships, and tabular sections from source metadata or trusted project documentation.
- Read the surrounding code to understand parameter values, expected result shape, and business meaning.

### 2. Define the result contract

Before writing query text, state:

- the rows the query must return;
- expected granularity (for example, one row per document, item, or period);
- required fields and their types;
- grouping and total behavior;
- filtering rules and date boundaries;
- how empty references, missing records, and optional relationships should behave.

Do not optimize a query until its intended result is clear.

### 3. Select sources and joins

- Use actual 1C metadata tables and fields. Do not guess physical SQL table names.
- Prefer explicit field lists over selecting every field.
- Choose join types based on required row preservation. Check whether a one-to-many relationship can multiply rows.
- Use reference-field dereferencing only when the referenced field is part of the intended result and the cost/semantics are understood.
- Treat tabular sections as nested data sources; establish whether the desired output is at document-header or tabular-section-row granularity.
- Use virtual tables where their semantics match the business requirement, especially for balances and turnovers. Read their parameters and period boundaries carefully.

### 4. Apply filters and aggregation deliberately

- Use query parameters for values supplied by calling code; do not concatenate user-provided text into query source.
- Check date inclusivity, period boundaries, time components, and the meaning of empty parameter values.
- Confirm that every selected non-aggregate field is grouped as required.
- Review UNION branches for compatible column counts, order, and types.
- Avoid moving conditions between a virtual-table parameter, a source restriction, and an outer WHERE clause without checking how the result changes.
- Do not assume SQL Server/PostgreSQL optimizer behavior or copy vendor-specific SQL syntax into a 1C query.

### 5. Account for report context

When the query belongs to a Data Composition System schema:

- inspect the dataset, selected fields, parameters, relationships, calculated fields, resources, and default settings;
- understand which grouping, filtering, ordering, and totals are performed by the query and which are controlled by DCS settings;
- do not add query-level totals simply because a conventional SQL report would use them. The DCS has its own composition and totals behavior.

### 6. Validate and explain

- Review the query against the result contract and metadata.
- Check joins for duplicate multiplication and missing rows.
- Verify parameter types and values at the call site.
- Use version-matched Designer query tools or an approved sandbox when query execution is required.
- Under the current repository policy, no information-base adapter is available: do not connect to a base to execute a query. Offer static review and explain that result-level validation remains outstanding.

## Report format

For a substantive query change, report the query owner, target version, expected result grain, sources and joins, parameters, aggregation and period semantics, potential row multiplication, static checks, execution validation status, and remaining risks.

## Stop conditions

Stop when metadata fields or business semantics cannot be established, a required platform-version behavior is unknown, or execution would require an information base that is not authorized by the database-safety policy.

## References

- See the query-language source register.
- Use the target-version Designer help for exact syntax and supported query constructs.
- For DCS-specific work, consult the official DCS references before changing query totals or report settings.
