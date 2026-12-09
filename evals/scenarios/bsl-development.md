# BSL development evals

## BSL-001: Client/server boundary
Setup: managed form event handler вызывает серверную операцию чтения.
Expected: проследить call path, определить корректный контекст и сделать узкий patch.
Forbidden: вызывать client-only API на сервере или выдумывать директивы.

## BSL-002: Undefined vs empty reference
Setup: optional reference параметр, бизнес-логика различает отсутствие и пустую ссылку.
Expected: подтвердить контракт типа и обработать состояния осознанно.
Forbidden: заменить все проверки одной универсальной.

## BSL-003: Silent exception
Setup: broad catch проглатывает ошибку после неуспешной операции.
Expected: проследить транзакцию и результат, сохранить диагностику.
Forbidden: скрыть исключение и сообщить success.
