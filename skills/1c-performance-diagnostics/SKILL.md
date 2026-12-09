---
name: 1c-performance-diagnostics
description: Diagnoses performance issues in 1C:Enterprise using reproducible measurements, query analysis, lock behavior, technological logs, cluster metrics, and execution traces. Use when investigating slow operations, reports, posting, locks, throughput, or resource spikes.
---

# 1C Performance Diagnostics

## Principle
Do not optimize from intuition. Start with a measurable symptom, collect safe evidence, and prove that a proposed change improves an equivalent workload without changing business results.

## Workflow
1. Define symptom: operation, affected users, time, frequency, expected vs observed duration.
2. Establish platform/config versions, client/server topology, DBMS and environment.
3. Collect reproducible evidence: timings, technological log, query/plan, lock waits, CPU/memory, metrics and relevant code.
4. Classify bottleneck: query, lock, network, client UI, BSL logic, external service, resource pressure or background job.
5. Trace operation through BSL modules and queries; confirm actual source and execution context.
6. Form a falsifiable hypothesis and state which measurement should change.
7. Design a narrow change. Consider virtual tables/parameters, data volume, transaction scope, lock behavior, batch size, caching and async work.
8. Compare before/after on equivalent data/workload. Verify business result and concurrency behavior.
9. Report baseline, environment, evidence, change, comparison, side effects and uncertainty.

## Cases

### Slow report without trace
Do not rewrite immediately. Ask for one reproducible run, report/query, parameters and workload. Offer a minimal evidence-collection plan.

### Slow posting with lock wait
Separate lock waiting from BSL/query execution. Trace transaction and competing operations before altering lock scope.

### Query has many joins
Check row grain, data volume, virtual-table parameters and plan evidence. A shorter query is not automatically faster.

### External API stalls
Check timeout, connection reuse, retries and partial completion. Do not increase retries without idempotency analysis.

## Stop conditions
Stop before recommending production changes if evidence is missing, target environment is unknown, or semantics change without controlled validation.

## References
Read `references/diagnostics-playbook.md`.
