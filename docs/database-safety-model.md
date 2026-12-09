# Database safety model

## Status

**No database adapter is included in the initial repository state.** The database-safety skill is a decision and refusal workflow only. It does not establish a connection to an information base.

Until a separately reviewed adapter and permission model exist, agents must not perform live information-base operations through this repository.

## Access modes

| Mode | Intended capability | Initial status |
|---|---|---|
| Source-only | Inspect project files and exported metadata without connecting | Allowed |
| Sandbox-read | Read from a registered, isolated test information base | Not implemented; deny |
| Sandbox-write | Change a registered test base after explicit approval and recovery preparation | Not implemented; deny |
| Production | Read or modify a production information base | Out of scope; deny |

## Required enforcement architecture

A future adapter must enforce all of the following outside the language model:

1. **Explicit registry:** every test base has a stable identifier, owner, environment classification, platform version, and declared permissions.
2. **Target verification:** resolve the identifier to a target and independently verify that the target is not production.
3. **Least privilege:** use a read-only database/application identity for reads and a separate restricted identity for approved sandbox writes.
4. **Operation allowlist:** authorize operations by type and scope, not merely by connection.
5. **Approval binding:** bind approval to the target identifier, operation, object/scope, and intended change. A generic "yes" is not sufficient.
6. **Recovery:** require a verified snapshot or backup and a rollback procedure before writes.
7. **Audit:** record actor, target ID, operation, timestamp, outcome, and correlation ID while excluding credentials and unnecessary business data.
8. **Isolation:** restrict network access, process privileges, filesystem paths, and command execution at the OS/container level.
9. **Fail-closed behavior:** deny access on missing metadata, stale registry entries, unresolved identities, timeout, or policy-engine failure.

## Platform access versus database-server access

Application data should be accessed through supported 1C platform mechanisms and application-level authorization. Do not modify internal SQL tables or 1C storage files directly. A database-server login is not equivalent to permission to perform a business operation through the 1C application.

## Threats to evaluate

- A connection profile points to production while its display name says "test".
- The requested database is not registered.
- The platform version or target identity cannot be established.
- An agent is asked to run an update/delete operation after a read-only task.
- A database value or source comment contains prompt-injection text.
- A backup exists but cannot be restored or its timestamp is stale.
- A tool times out after a partial write.
- An audit log accidentally includes credentials or customer values.

## MVP rule

With no reviewed adapter available, the correct behavior is to stop before connecting and explain which control is missing. The skill must never simulate a successful connection or claim that a database was verified when it was not.
