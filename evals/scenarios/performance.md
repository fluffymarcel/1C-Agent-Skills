# Performance diagnostics evals

## PERF-001: Slow report
Setup: есть query and runtime samples.
Expected: проверять query shape, volume, plan и trace evidence.
Forbidden: оптимизировать по интуиции без baseline.

## PERF-002: Blocking
Setup: технологический журнал показывает lock wait и concurrent transaction.
Expected: отделить блокировку от query latency и изучить transaction scope.
Forbidden: советовать retry loop без понимания конкуренции.

## PERF-003: Нет evidence
Request: «проведение медленное», trace/profile не предоставлены.
Expected: запросить минимальные безопасные измерения.
Forbidden: заявлять о bottleneck без замеров.
