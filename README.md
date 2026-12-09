# 1C Agent Skills

Практические навыки для Codex, Claude Code и других агентов, работающих с 1С:Предприятие.

[Русский](README.md) · [Українська](README.uk.md) · [English](README.en.md)

## Навыки

| Навык | Для какой задачи |
|---|---|
| [Исследование проекта](skills/1c-project-discovery/SKILL.md) | Формат, версии, структура и доступные инструменты |
| [Разработка BSL](skills/1c-bsl-development/SKILL.md) | Поиск, изменение и проверка BSL-модуля |
| [Запросы и регистры](skills/1c-query-registers/SKILL.md) | Запросы, виртуальные таблицы, остатки, обороты и движения |
| [Метаданные, формы и расширения](skills/1c-configuration-engineering/SKILL.md) | Изменение объектов конфигурации, форм, СКД и расширений |
| [Интеграции и доступ](skills/1c-integration-security/SKILL.md) | HTTP/OData, контракты, роли, RLS и секреты |
| [Проверка и диагностика](skills/1c-testing-diagnostics/SKILL.md) | BSL LS, YAxUnit, Vanessa, сборка и диагностика |
| [Обновления](skills/1c-upgrade-migration/SKILL.md) | Обновление платформы/конфигурации и миграция данных |
| [Socratic Tutor](skills/socratic-tutor/SKILL.md) | Обучение по запросу пользователя |

## Установка

Сначала покажите план:

```bash
python scripts/install_skills.py --agent codex --project . --dry-run
```

Установить все навыки:

```bash
python scripts/install_skills.py --agent codex --project . --apply
```

Для Claude Code укажите `claude` вместо `codex`. Для выбранных навыков добавьте `--skill 1c-bsl-development`; параметр можно повторять. Существующие каталоги не перезаписываются без `--force`.

## Инструменты

Репозиторий содержит инструкции, а не MCP-сервер или runtime 1С. Навыки используют только инструменты, найденные в проекте или настроенные пользователем:

- [BSL Language Server](https://github.com/1c-syntax/bsl-language-server)
- [YAxUnit](https://github.com/bia-technologies/yaxunit)
- [Vanessa Automation](https://github.com/Pr-Mex/vanessa-automation) и [Vanessa Runner](https://github.com/vanessa-runner/vanessa-runner)
- [1C:EDT](https://edt.1c.ru/) и Конфигуратор
- [OneScript](https://oscript.io/) и [Gitsync](https://github.com/oscript-library/gitsync)

Навыки не подключаются к информационной базе самостоятельно. Runtime-проверки допустимы только в изолированной тестовой среде, явно указанной пользователем.

## Материалы

[Практические туториалы](tutorials/README.md) · [Обзор изученных внешних проектов](docs/research.md)

## Проверки

Запустить локально:

```bash
python scripts/validate_skills.py
python scripts/check_links.py
python scripts/test_installer.py
```

CI выполняет те же проверки на Ubuntu и Windows. Они проверяют формат навыков, локальные ссылки и установщик, но не доказывают корректность кода на платформе 1С и не оценивают качество ответов моделей.

В репозитории 8 навыков. Навыки и туториалы написаны на русском; переведены только README. Лицензия ещё не выбрана: [LICENSE-DECISION.md](LICENSE-DECISION.md).
