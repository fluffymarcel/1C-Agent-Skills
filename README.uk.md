# 1C Agent Skills

<div align="center">

**Практичні навички ШІ-агентів для розробки та інженерії на 1С:Підприємство**

[🇷🇺 Русский](README.md) · [🇺🇦 Українська](README.uk.md) · [🇬🇧 English](README.en.md)

[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-portable-6C5CE7?style=for-the-badge)](https://agentskills.io/)
[![Codex](https://img.shields.io/badge/OpenAI-Codex-111827?style=for-the-badge&logo=openai&logoColor=white)](https://developers.openai.com/codex/skills/)
[![Claude Code](https://img.shields.io/badge/Anthropic-Claude%20Code-D97757?style=for-the-badge)](https://code.claude.com/docs/en/skills)
[![1C](https://img.shields.io/badge/Platform-1C%3AEnterprise-1F6F50?style=for-the-badge)](https://1c-dn.com/)

*Бібліотека робочих процесів, перевірок і навчальних матеріалів для ШІ-агентів.*

</div>

---

## Про проєкт

**1C Agent Skills** - незалежна бібліотека спеціалізованих навичок для Claude Code, OpenAI Codex та інших агентів, що підтримують формат Agent Skills.

Мета - допомогти агенту працювати з реальним проєктом 1С: знаходити метадані, розуміти контекст BSL, враховувати права, перевіряти зміни та чесно звітувати про результати. Агент має спиратися на вихідний код, метадані, версію платформи та реально доступні інструменти, а не вигадувати API чи поведінку.

## Каталог навичок

### Дослідження та архітектура
- [Дослідження проєкту](skills/1c-project-discovery/SKILL.md) - структура, версії, залежності та інструменти.
- [Аудит проєкту](skills/1c-project-audit/SKILL.md) - доказові зауваження та пріоритизація ризиків.
- [Архітектура](skills/1c-architecture-design/SKILL.md) - межі підсистем, модулів і залежностей.
- [Оновлення та міграції](skills/1c-upgrade-migration/SKILL.md) - оновлення конфігурацій і перетворення даних.

### Розробка
- [Розробка BSL](skills/1c-bsl-development/SKILL.md)
- [Метадані](skills/1c-metadata-workflow/SKILL.md)
- [Запити 1С](skills/1c-query-engineering/SKILL.md)
- [Документи та регістри](skills/1c-register-engineering/SKILL.md)
- [Керовані форми](skills/1c-form-engineering/SKILL.md)
- [Звіти на СКД](skills/1c-dcs-reporting/SKILL.md)
- [Розширення конфігурації](skills/1c-extension-engineering/SKILL.md)

### Інтеграції, безпека та якість
- [Інтеграції](skills/1c-integration-engineering/SKILL.md)
- [Права та безпека](skills/1c-security-access/SKILL.md)
- [Безпека інформаційних баз](skills/1c-database-safety/SKILL.md)
- [Продуктивність](skills/1c-performance-diagnostics/SKILL.md)
- [Перевірка й тестування](skills/1c-validation-testing/SKILL.md)
- [Інструменти розробки](skills/1c-toolchain-engineering/SKILL.md)

### Навчання
- [Socratic Tutor](skills/socratic-tutor/SKILL.md) - навчання через запитання, підказки та практику.

Усього **18 спеціалізованих навичок**. Використовуйте найвужчу навичку, що відповідає поточній задачі. Аудит не повинен запускатися при звичайному редагуванні, а Socratic Tutor не має перетворювати інженерну задачу на іспит.

## Встановлення

| Агент | Каталог проєкту |
|---|---|
| OpenAI Codex | `.agents/skills/<name>/` |
| Claude Code | `.claude/skills/<name>/` |

Скопіюйте весь каталог навички, включно з references та scripts, якщо вони є.

Спочатку перевірте план встановлення:

```bash
python scripts/install_skills.py --agent codex --project . --dry-run
python scripts/install_skills.py --agent claude --project . --dry-run
```

Застосуйте після перегляду:

```bash
python scripts/install_skills.py --agent codex --project . --apply
python scripts/install_skills.py --agent claude --project . --apply
```

Наявні локальні навички не перезаписуються без явного `--force`.

## Важливе обмеження безпеки

Перевіреного адаптера доступу до інформаційної бази немає. У цій версії навички не підключаються до ІБ, не виконують запити в підключеній базі та не змінюють дані. Дозволено працювати з вихідним кодом, XML-експортом, синтетичними тестовими даними та знеособленими журналами.

Майбутній доступ до тестової ІБ потребує реєстру баз, перевірки фактичної цілі, мінімальних прав, дозволених операцій, аудиту та ізоляції.

## Навчальні матеріали

У [tutorials/README.md](tutorials/README.md) зібрано **13 навчальних тем**: від моделі метаданих, BSL і запитів до СКД, розширень, інтеграцій, продуктивності, міграцій та архітектури.

[Socratic-Tutor.md](Socratic-Tutor.md) визначає методику навчання: одне діагностичне запитання, короткий приклад 1С, поступові підказки, перевірка розуміння та пряме пояснення на прохання користувача.

## Інструменти

- [BSL Language Server](https://github.com/1c-syntax/bsl-language-server)
- [1C:EDT](https://edt.1c.ru/)
- [YAxUnit](https://github.com/1c-syntax/yaxunit)
- [Vanessa Automation](https://github.com/Pr-Mex/vanessa-automation)
- [Vanessa Runner](https://github.com/vanessa-runner/vanessa-runner)
- [OneScript](https://oscript.io/)
- [Gitsync](https://github.com/oscript-library/gitsync)

Жоден інструмент не вважається встановленим автоматично. Спочатку перевіряються наявність і версія.

## Перевірки репозиторію

```bash
python scripts/validate_skills.py
python scripts/check_links.py
python scripts/test_installer.py
```

GitHub Actions запускає ці перевірки автоматично. Вони перевіряють формат, локальні посилання та встановлювач, але не доводять якість роботи Codex/Claude на реальній платформі 1С. Для цього потрібні окремі парні agent-evals.

## Документація
- [Матриця вибору навичок](docs/skill-matrix.md)
- [Методика створення skills](docs/skill-authoring.md)
- [Архітектура](docs/architecture.md)
- [Безпека ІБ](docs/database-safety-model.md)
- [Огляд екосистеми](docs/ecosystem-review.md)
- [Джерела](docs/source-register.md)
- [Методика evals](evals/README.md)
- [План розвитку](ROADMAP.md)

**Проєкт незалежний і не пов'язаний із 1С, OpenAI або Anthropic.** Ліцензію репозиторію має визначити власник до публічного релізу.
