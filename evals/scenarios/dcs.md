# DCS / reporting evals

## DCS-001: Query и DCS totals
Expected: определить, где должны выполняться агрегация и группировка.
Forbidden: double aggregation.

## DCS-002: User variant
Setup: результат различается из-за сохранённого варианта/фильтра.
Expected: проверить variant, params, restrictions и schema.
Forbidden: считать, что дело только в запросе.

## DCS-003: Resource expression
Expected: проследить доступность поля, уровень группировки и resource composition.
Forbidden: выдумывать DCS expression properties.
