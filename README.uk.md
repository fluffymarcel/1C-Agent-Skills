# 1C Agent Skills

Невелика колекція практичних Agent Skills для роботи з 1С:Підприємство в Codex, Claude Code та інших сумісних агентах.

[🇷🇺 Русский](README.md) · [🇺🇦 Українська](README.uk.md) · [🇬🇧 English](README.en.md)

## Навички

| Навичка | Призначення |
|---|---|
| [Дослідження проєкту](skills/1c-project-discovery/SKILL.md) | Розібратися в конфігурації та її структурі |
| [Розробка BSL](skills/1c-bsl-development/SKILL.md) | Писати й змінювати модулі BSL |
| [Запити](skills/1c-query-engineering/SKILL.md) | Проєктувати та виправляти запити 1С |
| [Метадані](skills/1c-metadata-engineering/SKILL.md) | Створювати й змінювати об'єкти конфігурації |
| [Керовані форми](skills/1c-managed-forms/SKILL.md) | Працювати з формами, командами та подіями |
| [СКД і звіти](skills/1c-dcs-reporting/SKILL.md) | Розробляти схеми компонування даних |
| [Документи та регістри](skills/1c-register-engineering/SKILL.md) | Проведення документів, рухи та залишки |
| [Розширення](skills/1c-extension-engineering/SKILL.md) | Змінювати типове рішення через розширення |
| [Інтеграції](skills/1c-integration-engineering/SKILL.md) | Обміни та HTTP-інтеграції |
| [Права й безпека](skills/1c-security-access/SKILL.md) | Ролі, права, RLS і привілейований режим |
| [Продуктивність](skills/1c-performance-diagnostics/SKILL.md) | Діагностика повільної роботи та блокувань |
| [Тестування](skills/1c-validation-testing/SKILL.md) | BSL LS, YAxUnit, Vanessa та збірка |
| [Аудит проєкту](skills/1c-project-audit/SKILL.md) | Пошук дефектів і технічних ризиків |
| [Оновлення й міграції](skills/1c-upgrade-migration/SKILL.md) | Планування оновлень і міграцій |
| [Архітектура](skills/1c-architecture-design/SKILL.md) | Проєктування підсистем і відповідальності |
| [Інструменти розробки](skills/1c-toolchain-engineering/SKILL.md) | EDT, Конфігуратор та інструменти спільноти |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Навчання розробці 1С на практичних задачах |

## Використання

Скопіюйте потрібну папку навички до каталогу проєкту:

- Codex: `.agents/skills/`
- Claude Code: `.claude/skills/`

Кожна навичка автономна. Не потрібно встановлювати всю колекцію.

## Принцип

Лише Markdown-навички. Без обов'язкових MCP-серверів, власних runtime, інсталяторів та додаткових залежностей.
