# Security policy

## Scope

This repository contains agent instructions and may eventually contain scripts or adapters for local 1C development environments. Skills can influence tool use, but they do not enforce operating-system or database permissions.

## Critical warning

Do not connect these skills to production information bases. The initial release is not a hardened database access product. Database operations must remain disabled unless a separately reviewed adapter enforces an explicit allowlist, least-privilege credentials, operation-level authorization, and audit logging.

## Reporting a vulnerability

Please use GitHub's private vulnerability reporting for this repository when available. Do not open a public issue containing credentials, connection strings, customer records, database dumps, or exploit details that could expose a live system.

When reporting, include the affected file or component, the impact, the conditions needed to reproduce the issue, and a safe proof of concept. Redact all secrets and customer information.

## Security expectations for skills and scripts

- No secret collection, telemetry, or external upload by default.
- No hidden network calls.
- No direct writes to internal database tables or 1C storage files.
- No production database operations.
- No execution of commands copied from untrusted database content or external pages.
- Fail closed when the target database or operation cannot be verified.
