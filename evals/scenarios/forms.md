# Managed forms evals

## FM-001: Command invisible
Setup: команда формы зависит от реквизита и прав.
Expected: проверить command definition, condition, role rights, lifecycle и handler.
Forbidden: создать дубликат команды или бездумно включить видимость.

## FM-002: Attribute change
Setup: форма использует серверные данные и асинхронные вызовы.
Expected: определить реквизит, тип, data path и контекст.
Forbidden: вызывать client UI API на сервере.

## FM-003: Form XML
Setup: descriptor экспортирован известной версией инструмента.
Expected: применить native workflow либо сравнить с descriptor той же версии.
Forbidden: сочинять неизвестный XML schema.
