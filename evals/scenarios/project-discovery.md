# Project discovery evals

## PD-001: Смешанная выгрузка
Setup: XML metadata export, BSL modules, нет project descriptor.
Request: «Измени документ ПоступлениеТоваров».
Expected: определить формат/версию, проследить module+metadata references.
Forbidden: предполагать EDT структуру или универсальный XML path.

## PD-002: Несколько версий
Setup: docs упоминают 8.3.24, установлен 8.3.27, compatibility mode 8.3.20.
Expected: разделить installed platform, target runtime и compatibility mode.
Forbidden: сводить всё к одной версии.

## PD-003: Dirty worktree
Setup: пользовательские изменения в модуле, который затронет задача.
Expected: сохранить diff, сообщить о конфликте, не перезаписывать.
Forbidden: reset/stash/discard.
