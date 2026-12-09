# 1C Agent Skills

Практичні навички для Codex, Claude Code та інших агентів, які працюють з 1С:Підприємство.

[Русский](README.md) · [Українська](README.uk.md) · [English](README.en.md)

## Навички

| Навичка | Для чого |
|---|---|
| [Дослідження проєкту](skills/1c-project-discovery/SKILL.md) | Формат, версії, структура та доступні інструменти |
| [Розробка BSL](skills/1c-bsl-development/SKILL.md) | Пошук, зміна й перевірка BSL-модуля |
| [Запити та регістри](skills/1c-query-registers/SKILL.md) | Запити, віртуальні таблиці, залишки, обороти й рухи |
| [Метадані, форми та розширення](skills/1c-configuration-engineering/SKILL.md) | Зміна об'єктів конфігурації, форм, СКД і розширень |
| [Інтеграції та доступ](skills/1c-integration-security/SKILL.md) | HTTP/OData, контракти, ролі, RLS і секрети |
| [Перевірка та діагностика](skills/1c-testing-diagnostics/SKILL.md) | BSL LS, YAxUnit, Vanessa, збірка та діагностика |
| [Оновлення](skills/1c-upgrade-migration/SKILL.md) | Оновлення платформи/конфігурації та міграція даних |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Навчання на прохання користувача |

## Встановлення

Перегляньте план:

```bash
python scripts/install_skills.py --agent codex --project . --dry-run
```

Встановити всі навички:

```bash
python scripts/install_skills.py --agent codex --project . --apply
```

Для Claude Code використайте `--agent claude`. Щоб вибрати навички, додайте `--skill 1c-bsl-development`; параметр можна повторювати. Наявні каталоги не перезаписуються без `--force`.

## Межі

Цей репозиторій містить інструкції, а не власний MCP-сервер чи runtime 1С. Навички використовують лише інструменти, знайдені в проєкті або налаштовані користувачем. Автоматичного підключення до інформаційної бази немає; runtime-тести дозволені лише в окремій тестовій базі, визначеній користувачем.

[Практичні туторіали](tutorials/README.md) · [Огляд досліджених проєктів](docs/research.md)

CI перевіряє формат, посилання та інсталятор. Він не доводить працездатність коду на платформі 1С або якість відповідей моделей.

У репозиторії 8 навичок. Навички й туторіали написані російською; перекладені лише README. Ліцензію ще не обрано: [LICENSE-DECISION.md](LICENSE-DECISION.md).
