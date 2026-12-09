# 1C Agent Skills

Небольшая коллекция практических Agent Skills для работы с 1С:Предприятие в Codex, Claude Code и других совместимых агентах.

[🇷🇺 Русский](README.md) · [🇺🇦 Українська](README.uk.md) · [🇬🇧 English](README.en.md)

## Навыки

| Навык | Назначение |
|---|---|
| [Исследование проекта](skills/1c-project-discovery/SKILL.md) | Разобраться в чужой конфигурации и её структуре |
| [Разработка BSL](skills/1c-bsl-development/SKILL.md) | Писать и изменять модули BSL |
| [Инженерия запросов](skills/1c-query-engineering/SKILL.md) | Проектировать и исправлять запросы 1С |
| [Метаданные](skills/1c-metadata-engineering/SKILL.md) | Создавать и изменять объекты конфигурации |
| [Управляемые формы](skills/1c-managed-forms/SKILL.md) | Работать с формами, командами и событиями |
| [СКД и отчёты](skills/1c-dcs-reporting/SKILL.md) | Разрабатывать схемы компоновки данных |
| [Документы и регистры](skills/1c-register-engineering/SKILL.md) | Проводить документы, формировать движения и считать остатки |
| [Расширения](skills/1c-extension-engineering/SKILL.md) | Изменять типовое решение через расширения |
| [Интеграции](skills/1c-integration-engineering/SKILL.md) | Создавать обмены и HTTP-интеграции |
| [Права и безопасность](skills/1c-security-access/SKILL.md) | Роли, права, RLS и привилегированный режим |
| [Производительность](skills/1c-performance-diagnostics/SKILL.md) | Искать причины медленной работы и блокировок |
| [Тестирование](skills/1c-validation-testing/SKILL.md) | BSL LS, YAxUnit, Vanessa и проверка сборки |
| [Аудит проекта](skills/1c-project-audit/SKILL.md) | Находить дефекты и технические риски |
| [Обновления и миграции](skills/1c-upgrade-migration/SKILL.md) | Планировать обновления и миграции |
| [Архитектура](skills/1c-architecture-design/SKILL.md) | Проектировать подсистемы и границы ответственности |
| [Инструменты разработки](skills/1c-toolchain-engineering/SKILL.md) | Работать с EDT, Конфигуратором и инструментами сообщества |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Учиться разработке 1С через практические задачи |

## Использование

Скопируйте нужную папку навыка в каталог проекта:

- Codex: `.agents/skills/`
- Claude Code: `.claude/skills/`

Например, для навыка BSL итоговый путь будет `.agents/skills/1c-bsl-development/SKILL.md`.

Каждый навык автономен. Необязательно устанавливать коллекцию целиком.

## Принцип

Только Markdown-навыки. Без обязательных MCP-серверов, собственных рантаймов, установщиков и дополнительных зависимостей. Навык подсказывает агенту рабочий порядок, но не притворяется инструментом, которого нет в проекте.
