# 1C Agent Skills

Практичні Agent Skills для розробки, супроводу й аналізу рішень на 1С:Підприємство з Codex, Claude Code та іншими сумісними агентами.

[Русский](README.md) · [Українська](README.uk.md) · [English](README.en.md)

## Що входить

Репозиторій відокремлює предметні знання 1С від інструментів, якими може користуватися агент. Skill задає робочий процес, але не замінює платформу 1С, EDT, Конфігуратор, тестову інформаційну базу або MCP-сервер.

### Навички

| Напрям | Навички |
|---|---|
| Дослідження та проєктування | [Дослідження проєкту](skills/1c-project-discovery/SKILL.md) · [Архітектура](skills/1c-architecture-design/SKILL.md) |
| Розробка | [BSL](skills/1c-bsl-development/SKILL.md) · [Метадані](skills/1c-metadata-engineering/SKILL.md) · [Керовані форми](skills/1c-managed-forms/SKILL.md) · [Розширення](skills/1c-extension-engineering/SKILL.md) |
| Облік і дані | [Документи та регістри](skills/1c-register-engineering/SKILL.md) · [Запити](skills/1c-query-engineering/SKILL.md) · [СКД і звіти](skills/1c-dcs-reporting/SKILL.md) · [Міграція даних](skills/1c-data-migration/SKILL.md) |
| Інтеграції та платформа | [Інтеграції](skills/1c-integration-engineering/SKILL.md) · [Дослідження API платформи](skills/1c-platform-api-research/SKILL.md) |
| Якість та експлуатація | [Тестування](skills/1c-validation-testing/SKILL.md) · [Діагностика runtime](skills/1c-runtime-debugging/SKILL.md) · [Продуктивність](skills/1c-performance-diagnostics/SKILL.md) · [Аудит](skills/1c-project-audit/SKILL.md) |
| Безпека та постачання | [Права й безпека](skills/1c-security-access/SKILL.md) · [Оновлення](skills/1c-upgrade-migration/SKILL.md) · [Релізи та розгортання](skills/1c-release-engineering/SKILL.md) |
| Інструменти та навчання | [Інструменти розробки](skills/1c-toolchain-engineering/SKILL.md) · [Socratic Tutor](skills/socratic-tutor/SKILL.md) |

### Документація проєкту

- [Навігація документацією](docs/README.md)
- [Встановлення окремих Skills у Codex і Claude Code](docs/installation.md)
- [Робочий цикл AI-агента](docs/agent-workflow.md)
- [Інструменти, MCP та аналізатори](docs/tooling-landscape.md)
- [Матриця сумісності платформ і інструментів](docs/compatibility-matrix.md)
- [Дослідження, туторіали та першоджерела](docs/research-library.md)
- [Перевірка якості й тестування](docs/validation-and-testing.md)
- [Безпека та межі повноважень](docs/security-boundaries.md)
- [Створення й підтримка Skills](docs/skill-authoring.md)
- [Аудит репозиторію](docs/audit-2026-12.md)
- [Практичні туторіали](tutorials/README.md)
- [Ручні eval-сценарії для перевірки Skills](evals/README.md)

## Використання

Скопіюйте потрібну папку навички до свого проєкту:

- Codex: .agents/skills/{skill-name}/
- Claude Code: .claude/skills/{skill-name}/

Наприклад: .agents/skills/1c-bsl-development/SKILL.md.

Навички є самостійними інструкціями Markdown. Репозиторій не встановлює платформу 1С, EDT, MCP-сервери чи тестове середовище та не підключається до інформаційної бази самостійно. Для реальних операцій потрібні окремо встановлені й явно дозволені інструменти. Див. [карту інструментів](docs/tooling-landscape.md).

## Принципи

1. Спочатку дослідження проєкту, потім зміни.
2. API платформи перевіряється для цільової версії.
3. Глибина перевірки відповідає ризику; статичний аналіз не є runtime-тестом.
4. Production, секрети й деструктивні операції мають бути захищені явним контролем.
5. Звіт містить докази, фактичні команди, результати та обмеження.
6. Skills залишаються переносними та не потребують обов'язкового runtime.

## Статус ліцензії

Зараз у репозиторії немає файлу LICENSE. Публічна доступність GitHub не надає автоматичного права копіювати, поширювати чи комерційно використовувати вміст. Сторонні проєкти наведені як посилання; їхній код і тексти навичок не копіюються. Детальніше: [LICENSE-DECISION.md](LICENSE-DECISION.md).

Основний текст навичок і документації наразі ведеться російською мовою.
