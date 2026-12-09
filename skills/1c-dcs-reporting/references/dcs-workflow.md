# DCS workflow reference

## Composition pipeline
1. Schema defines datasets, source queries, relationships, available fields, parameters and default settings.
2. Settings define groupings, selected fields, filters, ordering, resources and appearance.
3. Template composer creates an execution template.
4. Composition processor retrieves and aggregates data into a hierarchical result.
5. Output processor renders the spreadsheet/document view.

A rendered report is not a flat query result: groupings, charts, tables and settings affect output.

## Debugging checklist
- Which dataset supplies the field?
- What is its row grain?
- Can dataset relations multiply rows?
- Are parameters typed and passed correctly?
- Which variant was used?
- Is the field available to user settings?
- Does a restriction remove fields or records?
- Are totals composed in query or DCS?
- Does the output template display the resulting structure?
