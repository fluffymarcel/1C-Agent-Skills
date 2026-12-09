# Реестр источников

Дата пересмотра: 09.12.2026. Для утверждений, зависящих от версии платформы или инструмента, проверять актуальность перед выпуском и записывать используемую версию.

## 1. Формат навыков и агенты

- [OpenAI Skill Creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) - формат, description как механизм выбора, уровни свободы, progressive disclosure, итерация и проверка навыков.
- [OpenAI Skills API Guide](https://developers.openai.com/api/docs/guides/tools-skills) - назначение Agent Skills, структура каталога, локальные и hosted варианты.
- [ChatGPT Learn: Build Skills](https://learn.chatgpt.com/docs/build-skills) - применение навыков в Codex/ChatGPT, лимит списка, каталоги и опциональные метаданные.
- [Anthropic Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) - структура и модель загрузки.
- [Anthropic Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) - качество description, progressive disclosure, размеры файлов, evals и scripts.
- [Claude Code Skills](https://code.claude.com/docs/en/skills) - обнаружение навыков и возможности Claude Code.
- [Agent Skills specification](https://agentskills.io/specification) - открытая спецификация формата.

## 2. Официальная документация 1С

- [1C Developer Network](https://1c-dn.com/) - официальный портал разработчика.
- [Библиотека знаний 1С](https://1c-dn.com/library/) - руководства, обучающие материалы и справочник.
- [Рекомендации по разработке](https://1c-dn.com/library/development_recommendations/) - рекомендации по эффективному использованию возможностей платформы и оптимизации.
- [Общие требования к конфигурациям](https://1c-dn.com/library/common_application_requirements/) - общие требования к качеству и совместимости.
- [Руководство разработчика 8.3.27](https://1c-dn.com/library/tutorials/1c_enterprise_developer_guide_8_3_27/) - версия-ориентированное руководство; не переносить утверждения автоматически на другие версии.
- [Язык запросов: практическое руководство](https://1c-dn.com/library/tutorials/practical_developer_guide_query_language/) - синтаксис и семантика запросов.
- [Виртуальные таблицы запросов](https://1c-dn.com/library/tutorials/practical_developer_guide_theory_virtual_query_tables/) - назначение и параметры.
- [Регистры накопления](https://1c-dn.com/library/tutorials/practical_developer_guide_understanding_accumulation_registers/practical_developer_guide_accumulation_registers.htm) - измерения, ресурсы, регистраторы и движения.
- [Оборотные регистры накопления](https://1c-dn.com/library/tutorials/practical_developer_guide_understanding_turnover_accumulation_registers/) - отличие оборотной модели от регистра остатков.
- [Права доступа](https://1c-dn.com/1c_enterprise/access_rights/) - роли, базовые и интерактивные права, ограничения записей/полей, параметры сеанса и привилегированный режим.
- [Ограничения доступа на уровне записей](https://1c-dn.com/library/data_access_restrictions_operating_concepts_overview/) - концепция RLS и связанные объекты.
- [Расширения конфигурации](https://1c-dn.com/1c_enterprise/extensions/) - цели, применение, совместимость и порядок применения расширений.
- [Управление транзакционными блокировками](https://1c-dn.com/1c_enterprise/transaction_lock_management/) - автоматический, управляемый и комбинированный режимы.
- [Блокировки данных при проведении](https://1c-dn.com/library/tutorials/practical_developer_guide_locking_data_that_is_read_and_modified_during_posting/) - конкурентные сценарии чтения и изменения данных.
- [Пакетное перепроведение документов](https://1c-dn.com/library/group_documents_reposting/) - особенности перепроведения и итогов регистров.
- [Руководство EDT](https://edt.1c.ru/docs/) - проектная модель и штатные инструменты.

## 3. Инструменты сообщества

- [BSL Language Server](https://github.com/1c-syntax/bsl-language-server) - Language Server для BSL и OneScript.
- [BSL LS: диагностики](https://github.com/1c-syntax/bsl-language-server/blob/develop/docs/diagnostics/index.md) - список диагностик; часть правил может быть выключена по умолчанию.
- [BSL LS: конфигурация](https://github.com/1c-syntax/bsl-language-server/blob/develop/docs/features/ConfigurationFile.md) - настройки workspace, языка диагностик и правил.
- [YAxUnit](https://github.com/1c-syntax/yaxunit) - unit-тестирование BSL.
- [Vanessa Automation](https://github.com/Pr-Mex/vanessa-automation) - BDD/UI-автоматизация.
- [Vanessa Runner](https://github.com/vanessa-runner/vanessa-runner) - запуск сценариев и тестов.
- [OneScript](https://oscript.io/) - скриптовый runtime и инструменты.
- [Gitsync](https://github.com/oscript-library/gitsync) - синхронизация исходников с Git.

## 4. Экосистема Agent Skills для 1С

- [cc-1c-skills](https://github.com/Nikolay-Shirokov/cc-1c-skills) - полный цикл XML/CLI, конфигурации, формы, отчёты и тестирование.
- [msrv-tech/skills](https://github.com/msrv-tech/skills) - доменные навыки и тестовый контур.
- [1c-ai-development-kit](https://github.com/Arman-Kudaibergenov/1c-ai-development-kit) - skills, workflows и MCP; обязательно учитывать лицензию AGPL-3.0 перед любым reuse.
- [bsl-ai-toolkit](https://github.com/vgtitov/bsl-ai-toolkit) - агент-нейтральный toolchain, поиск по коду и работа с метаданными.
- [av-leschinskiy/1c-agent-skills](https://github.com/av-leschinskiy/1c-agent-skills) - узкие навыки и инструменты для BSL LS/YAxUnit/Vanessa.
- [1c-agent-bench](https://github.com/sh1no424/1c-agent-bench) - идея измерения агентных задач.

Подробное сравнение и выводы: [обзор экосистемы](ecosystem-review.md).

## 5. Учебные ресурсы и сообщества

- [1C Learning Version](https://online.1c.ru/catalog/free/learning.php) - проверить актуальные условия получения.
- [Infostart Forum](https://forum.infostart.ru/) - практические кейсы; проверять утверждения первичной документацией.
- [Infostart Education](https://edu.infostart.ru/) - курсы и материалы; оценивать программу, дату обновления и практическую часть.
- [Stepik](https://stepik.org/) - поиск актуальных курсов по BSL и платформе 1С.
- [Magerko AI Guide](https://magerko.github.io/ai-guide/ru/start/) - пример структуры учебной документации, не технический источник по 1С.

## 6. Гигиена источников

- Форумный ответ использовать как сигнал о проблеме, а не как единственный нормативный источник.
- Техническую возможность подтверждать документацией нужной версии или воспроизводимым тестом.
- Не копировать целиком документацию и сторонние навыки.
- Не считать лицензию открытого проекта разрешением переносить его текст/код в этот репозиторий.
- Не придумывать содержимое ссылок и курсов, если они не были проверены.
