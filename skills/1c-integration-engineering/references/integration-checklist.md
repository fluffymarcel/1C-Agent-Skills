# Integration checklist

## Contract
- URI/method/headers/content type
- schema/version
- encoding/timezone/numeric formats
- size limits/pagination/filtering
- stable errors and correlation ID

## Security
- Authentication and authorization are distinct
- TLS/certificate validation
- secrets outside Git and logs
- endpoint allowlist and egress policy
- data minimization

## Reliability
- bounded timeout/retry
- idempotency and duplicate handling
- ordering/concurrency
- partial completion/reconciliation
- backpressure/rate limiting

## Verification
- schema tests
- malformed/oversized payload
- auth failure/unauthorized user
- timeout/duplicate request
- contract compatibility
