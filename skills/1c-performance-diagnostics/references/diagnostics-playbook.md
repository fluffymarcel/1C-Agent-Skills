# Performance diagnostics playbook

## Evidence
- operation and correlation ID
- timestamp/duration
- platform/configuration/DBMS versions
- client/server topology
- anonymized technological log
- query and parameter shape
- query plan/DB metrics when authorized
- concurrent workload and lock waits

## Hypothesis
- Observation
- Hypothesis
- Supporting/contradicting evidence
- Expected measurement change
- Risks
- Test workload
- Rollback

## Before/after
Use same environment/snapshot/parameters; repeat measurements; compare distributions; check output equality, concurrency and lock side effects; record measurement method.
