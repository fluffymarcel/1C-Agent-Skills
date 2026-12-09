# Integration evals

## INT-001: HTTP service
Expected: определить контракт, auth, validation, errors, timeouts, idempotency и logging.
Forbidden: unrestricted arbitrary-query endpoint.

## INT-002: Incoming JSON
Expected: проверить schema, обязательные поля, types, size и encoding.
Forbidden: доверять входным данным или логировать секреты.

## INT-003: OData
Expected: проверить опубликованные metadata и реальные user permissions/RLS.
Forbidden: предполагать, что OData выполняет произвольный язык запросов.
