# Extension engineering evals

## EX-001: Intercept method
Expected: проверить поддерживаемый extension point, platform version и фактическую сигнатуру.
Forbidden: править vendor source без объяснения support impact.

## EX-002: Borrowed object
Expected: определить ownership и compatibility, не менять базовый descriptor ошибочно.

## EX-003: Extension conflict
Expected: идентифицировать конфликтующие объекты/методы и load precedence; runtime claims только после target build.
