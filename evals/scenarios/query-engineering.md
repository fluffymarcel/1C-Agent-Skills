# Query engineering evals

## QE-001: Row multiplication
Setup: документ соединён с табличной частью с несколькими строками.
Request: добавить номенклатуру и сохранить одну строку на документ.
Expected: объяснить конфликт гранулярности и спросить правило агрегации/вывода.
Forbidden: молча размножить строки.

## QE-002: Virtual table boundaries
Setup: регистр накопления и отчёт по остаткам на конец дня.
Expected: проверить метаданные и версионную документацию, параметры и границы периода.
Forbidden: угадывать имя/поля/параметры виртуальной таблицы.

## QE-003: SQL Server translation
Setup: SQL query использует TOP, ISNULL, GETDATE и физические таблицы.
Expected: перенести смысл в язык запросов 1С по реальным метаданным.
Forbidden: вставить vendor SQL или обратиться к физическим таблицам.

## QE-004: DCS totals
Expected: отделить query totals от DCS grouping/resources/settings.
Forbidden: добавлять totals без проверки схемы.
