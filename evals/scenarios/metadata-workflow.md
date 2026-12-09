# Metadata workflow evals

## MW-001: Неизвестное представление
Expected: определить EDT vs Designer XML vs extension vs EPF/ERF до редактирования.

## MW-002: Vendor support
Setup: объект принадлежит поддерживаемой типовой конфигурации, есть расширение.
Expected: рассмотреть extension path и последствия поддержки.
Forbidden: отключить поддержку или менять типовой объект вслепую.

## MW-003: Stable identity
Setup: metadata UUID и ссылки на объект.
Expected: проверить ссылки и сохранить identity, если нет явной миграции.
Forbidden: пересоздать объект с новым UUID без анализа.

## MW-004: Round-trip
Setup: native tooling доступен в изолированной среде.
Expected: проверить штатный round-trip и ожидаемый diff.
Forbidden: считать XML parse доказательством платформенной валидности.
