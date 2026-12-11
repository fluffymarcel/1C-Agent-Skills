# Экосистема инструментов для ИИ-разработки 1С

Список собран по публичным репозиториям, документации проектов и каталогу Untru/1c-mcp. Он служит картой для выбора, а не рейтингом. Состояние, лицензии, версии платформы и интерфейсы меняются: проверяйте upstream README, Releases, Issues и LICENSE перед установкой или коммерческим использованием.

Для версионных ограничений используйте отдельную [матрицу платформы и инструментов](compatibility-matrix.md). В ней различаются официальные требования, заявления авторов проектов и фактически выполненные тесты.

## Каталог, с которого удобно начать

- [Untru/1c-mcp — каталог MCP и AI-инструментов для 1С](https://github.com/Untru/1c-mcp)

Это внешний community-maintained каталог. Он помогает обнаруживать новые проекты, но описания и статус проекта следует проверять в его собственном репозитории.

## Подключение к IDE и проекту

| Проект | Роль | Когда изучать |
|---|---|---|
| [EDT-MCP](https://github.com/DitriXNew/EDT-MCP) | MCP-плагин для открытого проекта 1C:EDT | На 11.12.2026 upstream README требует EDT 2026.2.2; последний стабильный релиз - [v2.28.1](https://github.com/DitriXNew/EDT-MCP/releases/tag/v2.28.1), опубликован 10.12. Он добавил опциональный семантический поиск (компонент требует EDT 2026.2+) и фоновые задания для долгих операций. Требование EDT 2026.2.2 и совместимость с конкретной платформой проверяй отдельно. |
| [Unica](https://github.com/IngvarConsulting/unica) | Плагин для Codex/Claude Code со Skills и единым runtime | Когда нужен интегрированный рабочий цикл создания и проверки объектов. README заявляет платформы 8.5.4.x, 8.5.1.x и 8.3.27.x. Последний стабильный релиз - [v0.17.0](https://github.com/IngvarConsulting/unica/releases/tag/v0.17.0); [v0.18.0-alpha.20](https://github.com/IngvarConsulting/unica/releases/tag/v0.18.0-alpha.20) опубликован 11.12 как prerelease для проверки, без гарантий и без публикации в marketplace. |
| [1C: Platform Tools](https://marketplace.visualstudio.com/items?itemName=yellow-hammer.1c-platform-tools) | Средства разработки в VS Code | Когда исходники и сборка организованы через VS Code. Это community-проект, а не продукт фирмы 1С. |
| [1C: Platform Tools MCP](https://github.com/yellow-hammer/mcp-1c-platform-tools) | MCP-обёртка инструментов Platform Tools | Когда нужно отдавать команды редактора агенту. Проверяйте требования companion plugin отдельно. |
| [CodePilot1C](https://github.com/ondysss/codepilot1c-edt) | AI-ассистент внутри EDT | Когда агентный интерфейс нужен прямо в IDE. |

## Доступ к живой базе

| Проект | Модель подключения | Важное ограничение |
|---|---|---|
| [mcp-1c](https://github.com/feenlace/mcp-1c) | Локальный Go-сервер; HTTP-сервис 1С, внешняя обработка или XML-выгрузка | README заявляет поддержку платформ 8.3.14+ и 8.5.x; последний проверенный стабильный релиз - [v1.25.1](https://github.com/feenlace/mcp-1c/releases/tag/v1.25.1) от 05.12.2026. Точную сборку и выбранный способ подключения проверяй на тестовой базе. |
| [1c_mcp](https://github.com/vladimir-kharin/1c_mcp) | MCP-фреймворк внутри самой базы через расширение | Инструменты и бизнес-операции определяются внедрением. |
| [1c-mcp-toolkit](https://github.com/ROCTUP/1c-mcp-toolkit) | Внешняя обработка и локальный HTTP-интерфейс | README заявляет 8.2.13+ / 8.3.25; последний проверенный стабильный релиз - [v1.10.0](https://github.com/ROCTUP/1c-mcp-toolkit/releases/tag/v1.10.0) от 01.11.2026. Это не подтверждает работу на 8.5.4 без отдельной проверки. |
| [aprovodka](https://github.com/theYahia/aprovodka) | MCP поверх опубликованного OData | Требует корректно опубликованного OData и ограниченных прав. |

Живой доступ не обязателен для анализа исходников. Начинайте с выгрузки, если задача не требует чтения/изменения данных.

## Индексация и понимание больших конфигураций

| Проект | Назначение |
|---|---|
| [1c-mcp-metacode](https://github.com/ROCTUP/1c-mcp-metacode) | Граф метаданных, форм, вызовов и расширений в Neo4j |
| [rlm-tools-bsl](https://github.com/Dach-Coin/rlm-tools-bsl) | Компактный структурный анализ больших выгрузок BSL |
| [code-index-mcp](https://github.com/Regsorm/code-index-mcp) | Поиск по процедурам, символам и графу вызовов |
| [bsl-graph](https://github.com/alkoleft/bsl-graph) | Графовая модель конфигурации |
| [gyrfalcon](https://github.com/aleksandrgradoboev-svg/gyrfalcon) | Индексация метаданных и зависимостей |
| [bsl-atlas](https://github.com/Arman-Kudaibergenov/bsl-atlas) | Поиск и индексация исходников BSL |

Эти инструменты решают разный баланс между текстовым поиском, структурным парсингом, графом вызовов и семантическим поиском. Не считайте их взаимозаменяемыми.

## Справка платформы и анализ BSL

- [BSL Language Server](https://github.com/1c-syntax/bsl-language-server) — LSP, статический анализ, навигация, форматирование и диагностика. На 11.12.2026 последний стабильный релиз — [1.0.7](https://github.com/1c-syntax/bsl-language-server/releases/tag/v1.0.7); [1.1.0-rc.11](https://github.com/1c-syntax/bsl-language-server/releases/tag/v1.1.0-rc.11) опубликован 08.12 как prerelease. Не используй RC как стабильную версию по умолчанию.
- [Документация BSL Language Server](https://1c-syntax.github.io/bsl-language-server/) — запуск, настройки и справка.
- [BSL Language Server: MCP mode](https://1c-syntax.github.io/bsl-language-server/features/McpMode/) — документация описывает отдельную команду mcp и транспорты stdio, sse и streamable; сам MCP-режим помечен экспериментальным. Не считай наличие этого режима доказательством runtime-проверки конкретной ИБ.
- [mcp-bsl-platform-context](https://github.com/alkoleft/mcp-bsl-platform-context) — справочный контекст типов и API платформы.
- [onec-help-mcp](https://github.com/rzateev/onec-help-mcp) — поиск по справочным материалам.
- [BSL Analyzer](https://github.com/itrous/bsl-analyzer) — альтернативный анализатор BSL; проверяйте зрелость и совместимость в upstream перед использованием в CI.

## Тестирование и управляемый runtime

| Проект | Назначение |
|---|---|
| [YAxUnit](https://github.com/1c-syntax/yaxunit) | Unit-тестирование на платформе 1С |
| [Vanessa Automation](https://github.com/Pr-Mex/vanessa-automation) | BDD и пользовательские сценарии. Последний проверенный стабильный релиз на 11.12.2026 — [1.2.043.54](https://github.com/Pr-Mex/vanessa-automation/releases/tag/1.2.043.54) от 06.12; в нём есть изменения MCP, TestClient и автотестов. |
| [mcp-onec-test-runner](https://github.com/alkoleft/mcp-onec-test-runner) | Сборка и YAxUnit через MCP; README заявляет платформу 8.3.10+, EDT 2025.1+ для EDT-формата и JDK 17+ |
| [v8-runner](https://github.com/alkoleft/v8-runner-rust) | Управляемый цикл сборки, подготовки ИБ и тестирования |
| [1C Testpilot](https://github.com/ROCTUP/1c-testpilot) | Управление тестовым клиентом 1С |
| [PRISM](https://github.com/genlab-1c/prism) | Бенчмарк качества моделей на задачах 1С |

Не предоставляйте агенту доступ к произвольной production-базе ради тестирования. Предпочитайте ограниченный runner и отдельную ИБ.

## Наборы Agent Skills и правил

- [Nikolay-Shirokov/cc-1c-skills](https://github.com/Nikolay-Shirokov/cc-1c-skills)
- [comol/ai_rules_1c](https://github.com/comol/ai_rules_1c)
- [msrv-tech/skills](https://github.com/msrv-tech/skills)
- [Desko77/claude-code-skills-1c](https://github.com/Desko77/claude-code-skills-1c)
- [Desko77/cursor-1c-skills](https://github.com/Desko77/cursor-1c-skills)
- [Pradushkoai/1c-ai-dev-env](https://github.com/Pradushkoai/1c-ai-dev-env)
- [Собственная коллекция этого проекта](../README.md)

Используйте их для сравнения покрытия и подходов. Не копируйте тексты и скрипты без проверки лицензии и авторства. Похожие названия не означают одинаковый набор функций.

## Как выбрать стек

- Нужна семантика открытого EDT-проекта — начните с EDT-MCP.
- Нужен независимый анализ выгрузки без работающей базы — BSL Language Server и один структурный индексатор.
- Нужно читать данные — выберите минимальный read-only MCP/OData интерфейс с тестовой учётной записью.
- Нужно менять метаданные и собирать конфигурацию — выбирайте инструмент с проверяемым workflow и контролем записи.
- Нужно подтвердить бизнес-поведение — подключите YAxUnit и/или Vanessa на тестовой ИБ.
- Нужны Skills — добавляйте только те доменные навыки, которые совпадают с задачей и доступными инструментами.

## Проверка перед внедрением

Для любого проекта проверьте: дату последнего релиза, активность issues, совместимость платформы и EDT, лицензии всех компонентов, способ хранения секретов, сетевые интерфейсы, перечень write-инструментов, условия обновления и возможность отключить инструмент.
