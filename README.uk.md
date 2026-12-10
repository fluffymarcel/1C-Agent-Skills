# 1C Agent Skills

Невелика колекція практичних Agent Skills для Codex, Claude Code та інших сумісних ІІ-агентів, що працюють із 1С:Підприємство та BSL.

[🇷🇺 Русский](README.md) · [🇺🇦 Українська](README.uk.md) · [🇬🇧 English](README.en.md)

## Навички

| Навичка | Коли використовувати |
|---|---|
| [Дослідження проєкту](skills/1c-project-discovery/SKILL.md) | Перед першою роботою в незнайомому проєкті |
| [Розробка BSL](skills/1c-bsl-development/SKILL.md) | Процедури, функції, загальні модулі, клієнт/сервер |
| [Інженерія запитів](skills/1c-query-engineering/SKILL.md) | Запити, віртуальні таблиці, підсумки |
| [Метадані](skills/1c-metadata-engineering/SKILL.md) | Структура конфігурації та об'єкти |
| [Керовані форми](skills/1c-managed-forms/SKILL.md) | Форми, команди, реквізити, UI |
| [СКД і звіти](skills/1c-dcs-reporting/SKILL.md) | Схеми компонування та звіти |
| [Документи та регістри](skills/1c-register-engineering/SKILL.md) | Проведення, рухи, залишки, транзакції |
| [Розширення](skills/1c-extension-engineering/SKILL.md) | Запозичені об'єкти й перехоплення |
| [Інтеграції](skills/1c-integration-engineering/SKILL.md) | HTTP, REST, OData, JSON/XML |
| [Права й безпека](skills/1c-security-access/SKILL.md) | Ролі, права, RLS |
| [Продуктивність](skills/1c-performance-diagnostics/SKILL.md) | Запити, блокування, технологічний журнал |
| [Тестування](skills/1c-validation-testing/SKILL.md) | Статичний аналіз, збірка, YAxUnit, UI |
| [Аудит проєкту](skills/1c-project-audit/SKILL.md) | Окремий read-only аудит |
| [Оновлення й міграції](skills/1c-upgrade-migration/SKILL.md) | Платформа, релізи, дані |
| [Архітектура](skills/1c-architecture-design/SKILL.md) | Нова підсистема або великий рефакторинг |
| [Інструменти розробки](skills/1c-toolchain-engineering/SKILL.md) | EDT, Designer, ibcmd, BSL LS, CI |
| [Інженерний цикл](skills/1c-engineering-workflow/SKILL.md) | Складні задачі з планом і кількома перевірками |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Лише коли користувач просить навчати |

Не завантажуйте всю колекцію для кожної задачі. Почніть з одного профільного Skill; другий додавайте лише коли задача перетинає два домени. Спільні правила доказів - у [EVIDENCE.md](EVIDENCE.md).

## Встановлення
- Codex: `.agents/skills/<skill-name>/SKILL.md`
- Claude Code: `.claude/skills/<skill-name>/SKILL.md`

Для інших агентів перевіряйте формат у їхній документації.

## Принципи
Лише Markdown Skills, без обов'язкових MCP-серверів або runtime. Інструмент вважається доступним лише після фактичної перевірки. Відсутній звіт, не знайдені тести чи неготовий індекс не означають успіх. Не змінюйте робочу ІБ або production без явного дозволу.

Перевірка: `python scripts/validate_skills.py`. Регресійні сценарії: [evals/README.md](evals/README.md).
