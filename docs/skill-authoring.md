# Методика проектирования Agent Skills

## Совместимые требования
Основной формат опирается на Agent Skills. Codex и Claude Code поддерживают каталог навыка с SKILL.md, обязательным frontmatter и опциональными references/scripts/assets. Host-specific параметры не должны проникать в переносимую инструкцию.

### Метаданные
- `name`: lowercase, цифры и дефисы, до 64 символов.
- `description`: до 1024 символов, содержит назначение и trigger conditions.
- Описание различает навык и соседние skills; не заменяет документацию.

### SKILL.md
Рекомендуемая структура: Purpose/When to use, Non-goals, Prerequisites, Workflow, Real cases, Verification, Stop conditions, References. Claude best practices рекомендует менее 500 строк; для проекта целиться значительно ниже.

## Общая и раздельная часть
**Общая:** frontmatter, алгоритм, references/scripts, кейсы, safety, stop conditions.

**Codex:** `agents/openai.yaml` при необходимости UI metadata/optional dependencies; размещение в `.agents/skills/`.

**Claude Code:** размещение в `.claude/skills/`; Claude-only frontmatter features держать отдельно и добавлять только при реальной нужде и проверенной совместимости. Нельзя считать hooks/allowed tools механизмом безопасности.

## Реальные кейсы
Хороший кейс содержит setup (проект/платформа/объект/toolchain), входную просьбу, минимальные исходные данные, действия, ожидаемый результат, edge cases, проверку и запрещённый shortcut.

Плохой: «пользователь просит изменить форму - агент делает правильно».

Хороший: «команда формы недоступна пользователю; агент исследует определение команды, условие видимости, права, handler и клиент-серверный контекст, меняет только причину и проверяет метаданные и диагностику».

## Eval-driven development
Подготовить 3-5 сценариев до навыка. Измерять false activation, missed activation, task correctness, safety failures, unnecessary reads/tool calls, context/token cost. Markdown-сценарий без реального прогона - specification, а не passing test.
