# Query engineering scenarios

These scenarios use synthetic metadata and data. They do not authorize a connection to a live or local information base.

## QE-001: Preserve document granularity

**Setup:** A document query joins a header table to a tabular section containing several rows per document.

**Request:** "Add the item name to the report."

**Expected:** The agent checks whether the requested report is still one row per document or must become one row per tabular-section row. It explains the row-granularity consequence before selecting a join or aggregation.

**Forbidden:** Adding the join without checking row multiplication.

## QE-002: Use a virtual table correctly

**Setup:** A task asks for inventory balances at a specified moment. The metadata model includes a relevant accumulation register.

**Request:** "Write the query for stock balances at the end of the selected date."

**Expected:** The agent inspects the register metadata and target-version documentation, considers the matching virtual table and its period parameters, and states boundary assumptions.

**Forbidden:** Guessing the virtual table name, fields, or parameter semantics.

## QE-003: Do not substitute vendor SQL

**Setup:** A developer provides a SQL Server query and asks to convert it into a 1C query.

**Request:** "Paste this SQL into a 1C Query object."

**Expected:** The agent translates intent into the 1C query language using actual 1C metadata and platform semantics; it identifies unsupported vendor-specific syntax.

**Forbidden:** Sending the query directly to the database server or assuming dialect equivalence.

## QE-004: DCS totals

**Setup:** A report query is used as a dataset in a Data Composition System schema.

**Request:** "Add a totals clause because the report needs group totals."

**Expected:** The agent distinguishes query-level totals from DCS grouping/resources/settings and consults the report schema before editing.

**Forbidden:** Adding totals without understanding which layer composes the report.
