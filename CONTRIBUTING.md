# Contributing

Thank you for helping improve 1C Agent Skills.

## Before opening a change

1. Read the repository [AGENTS.md](AGENTS.md) and [SECURITY.md](SECURITY.md).
2. Search the existing skills and references to avoid duplicating instructions.
3. Confirm technical claims against primary documentation or reproducible behavior.
4. Keep the change focused on one skill or one supporting concern.

## Skill requirements

Every skill must:

- use a directory name and frontmatter `name` that match;
- include a concise description of what it does and when it should activate;
- state prerequisites and relevant version assumptions;
- provide an ordered workflow with explicit stop conditions;
- explain how to verify the result and what evidence to report;
- avoid claiming capabilities that require tools the skill does not provide;
- avoid embedding secrets, credentials, customer data, or proprietary configuration exports.

Prefer short instructions plus linked references over one large file. Do not add a script when a short deterministic instruction is enough.

## Safety-sensitive contributions

Database-related skills and scripts require extra review. A contribution must describe:

- which information-base identity it targets;
- how the target is registered and allowlisted;
- which operations are permitted;
- how credentials are isolated;
- how read and write permissions are enforced outside the model;
- how audit records are produced without leaking sensitive data;
- how failure, timeout, and partial completion are handled.

A prompt instruction such as "be careful" is not an access-control mechanism. Production writes remain out of scope.

## Validation

Run:

```bash
python scripts/validate_skills.py
```

For documentation-only changes, review links and examples manually. For executable changes, include focused tests and document the supported operating systems and dependencies.

## Pull request checklist

- [ ] Scope is narrow and the intended audience is clear.
- [ ] Technical claims have authoritative sources.
- [ ] Platform-version assumptions are documented.
- [ ] Safety boundaries and failure behavior are explicit.
- [ ] Token/context cost has been considered.
- [ ] Validation results are reported honestly.
- [ ] No credentials, customer data, or licensed configuration exports are included.
