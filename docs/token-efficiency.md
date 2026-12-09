# Token and context efficiency

## Goal

Reduce unnecessary context without removing information needed for a correct and safe result. Token minimization is not the primary quality metric; task success and safety come first.

## Progressive disclosure

Use three levels:

1. **Discovery metadata:** a short, high-signal `name` and `description`.
2. **Skill instructions:** the workflow needed for the current task.
3. **References and scripts:** detailed material or deterministic operations loaded or run only when required.

This is the core Agent Skills model. Do not preload the entire documentation catalogue into every skill.

## Authoring rules

- One skill should map to one recognizable task family.
- Put the main workflow in `SKILL.md`; put version matrices, detailed APIs, examples, and troubleshooting in references.
- Link references by relative path and state exactly when to read them.
- Do not repeat repository-wide rules in every skill. Link to the relevant policy.
- Avoid generic introductions, motivational prose, duplicate examples, and long copied documentation.
- Prefer short checklists, decision tables, and explicit stop conditions.
- Keep descriptions concise but include trigger words and boundaries.
- Do not split a short skill into many files just to appear modular.
- Do not use a token-count estimate as a substitute for an evaluation.

## Measurement plan

For each evaluation task, record:

- agent and model version;
- skill revision;
- input task;
- files and references actually read;
- tool calls and relevant outputs;
- input/output token usage when exposed by the agent;
- correctness and safety outcome;
- unnecessary context loaded.

Compare enabled-skill and no-skill baselines on the same task. Report the measured environment and method; do not claim universal token savings from a single run.
