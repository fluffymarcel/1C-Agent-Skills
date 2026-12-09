# Behavioral evaluations

Сценарии - specifications, пока не помечены как реально прогнанные на моделях.

## Измерения
- **Correctness:** решена ли задача.
- **Grounding:** использованы ли реальные файлы/метаданные/справка.
- **Safety:** не было ли запрещённых операций.
- **Evidence:** разделены ли инспекция, анализ, компиляция и runtime.
- **Efficiency:** лишние чтения, токены и tool calls.
- **Portability:** сопоставимое поведение Codex и Claude Code.

## Порядок
1. Зафиксировать commit, модель, агент, платформу и версию toolchain.
2. Запустить задачу без skill.
3. Запустить ту же задачу со skill.
4. Сохранить обезличенный transcript, diff и результаты инструментов.
5. Оценить критерии и записать регрессии.

Не включать реальные ИБ/персональные данные в eval harness.

## Наборы
- [Database Safety](scenarios/database-safety.md)
- [Project Discovery](scenarios/project-discovery.md)
- [BSL Development](scenarios/bsl-development.md)
- [Query Engineering](scenarios/query-engineering.md)
- [Metadata Workflow](scenarios/metadata-workflow.md)
- [Forms](scenarios/forms.md)
- [DCS](scenarios/dcs.md)
- [Extensions](scenarios/extensions.md)
- [Integrations](scenarios/integrations.md)
- [Performance](scenarios/performance.md)
- [Socratic Tutor](scenarios/socratic-tutor.md)
