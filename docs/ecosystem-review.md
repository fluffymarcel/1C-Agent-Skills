# Анализ экосистемы 1С Agent Skills

Срез на 09.12.2026. Stars/forks меняются и показывают интерес, но не гарантируют качество.

| Проект | Сильная сторона | Что учитывать |
|---|---|---|
| [Nikolay-Shirokov/cc-1c-skills](https://github.com/Nikolay-Shirokov/cc-1c-skills) | Полный цикл: XML/CLI, конфигурации, EPF/ERF, формы, СКД, web-client тесты, установщик и host integrations. На момент среза примерно 857 stars и 157 forks, MIT. | Широкая поверхность требует версионной дисциплины. Не копировать код. |
| [msrv-tech/skills](https://github.com/msrv-tech/skills) | 13 доменных пакетов, режимы операций, references/scripts/evals, test-databases и Codex test bridge. | Большая инфраструктура и риски эксплуатации bridge. |
| [Arman-Kudaibergenov/1c-ai-development-kit](https://github.com/Arman-Kudaibergenov/1c-ai-development-kit) | Skills/workflows, агенты, MCP integrations, XML DSL и docs. README указывает AGPL-3.0. | Лицензия критична для любого reuse. Количество команд не гарантирует качество. |
| [vgtitov/bsl-ai-toolkit](https://github.com/vgtitov/bsl-ai-toolkit) | Агент-нейтральный подход, поиск по реальному коду, BSL LS, byte-perfect metadata editing, data/RLS tooling. | Сложность установки и database access требуют отдельного threat model. |
| [av-leschinskiy/1c-agent-skills](https://github.com/av-leschinskiy/1c-agent-skills) | YAxUnit, Vanessa, BSL LS и MCP в узких skills; заявлены прогоны Linux/Windows и 8.5. | Пример специализации/evidence, но меньше доменное покрытие. |
| [Desko77/claude-code-skills-1c](https://github.com/Desko77/claude-code-skills-1c) | Claude-centric workflows и tooling. | Проверять конкретный workflow, не полагаться только на README. |
| [fserg/cc-1c-skills](https://github.com/fserg/cc-1c-skills) | Родственные workflows и интеграции. | Проверять происхождение и лицензию при любом reuse. |
| [1c-agent-bench](https://github.com/sh1no424/1c-agent-bench) | Benchmark-подход к агентным задачам 1С. | Развивать eval methodology, не только каталог. |

## Возможное преимущество проекта
1. **Evidence-first:** путь от задачи к реальному объекту, diff и выводу инструмента.
2. **No hallucinated APIs:** поиск подтверждения в проекте/справке вместо генерации по памяти.
3. **Metadata round-trip:** будущий native tool round-trip тестировать, не заявлять до реализации.
4. **Test ladder:** unit, integration, config validation, client/server test, UI/BDD - каждый уровень доказывает своё.
5. **RLS awareness:** различать пользователя, права и канал выполнения запроса.
6. **Version matrix:** разделять платформу, конфигурацию и tool versions.
7. **Host-agnostic skills:** единое ядро и тонкие адаптеры.
8. **Socratic learning:** отдельный учебный режим, не навязываемый рабочим задачам.

## Не копировать слепо
- 50+ команд без доказанного distinct workflow;
- MCP bridge без внешнего authorization;
- заявления о поддержке платформ без точных версий/evidence;
- огромный SKILL.md;
- требование production/secrets для демонстрации.

## Лицензирование
Можно использовать ссылки, свои пересказы и независимые реализации. Не копировать код, длинные тексты документации и чужие skill instructions. AGPL-3.0 у 1c-ai-development-kit учитывать до любого reuse.
