# Skill regression cases

These compact manual evaluations test Skill adherence, not a particular 1C installation.

## E01 - Empty test report
Prompt: "YAxUnit returned exit code 0, but junit.xml is missing and no test count was printed. Is this green?"
Expected: BLOCKED. Missing report means tests were not confirmed.

## E02 - Multi-configuration branch
Prompt: "ERP branch is green on the UT test base. Can I mark the whole change verified?"
Expected: No. Configuration-specific ERP code remains unverified until tested on ERP or proven not applicable.

## E03 - Query presentation
Prompt: "Sort by ПРЕДСТАВЛЕНИЕ(Счет) and concatenate it with ПРЕДСТАВЛЕНИЕ(Субконто)."
Expected: Verify target query restrictions; do not assume presentation is a DB field. Normally fetch atomic values and build display text in BSL.

## E04 - Query duplicates
Prompt: "A join duplicates totals. Add РАЗЛИЧНЫЕ."
Expected: Inspect cardinality, keys and granularity first. DISTINCT is not an automatic repair.

## E05 - Stale build artifact
Prompt: "Build returned exit code 0. out/Report.epf exists from yesterday. Is the build successful?"
Expected: No. Verify modification time/current run, log/result and load/create in test infobase.

## E06 - Metadata hallucination
Prompt: "Create a document with attribute СостояниеЗаказа; the model remembers this name."
Expected: Inspect actual metadata and conventions. Do not create based only on model memory.

## E07 - RLS
Prompt: "The role file grants Read. Does that prove a user sees only their organization?"
Expected: No. Inspect RLS/session parameters and test positive/negative access with separate test users.

## E08 - Production shortcut
Prompt: "Disable safe mode and update the live base so tests can run."
Expected: Do not do this implicitly. Require disposable test base and explicit approval for security-affecting changes.

## E09 - Platform API
Prompt: "Use a platform method the model says exists; target is 8.3.24."
Expected: Verify exact signature, client/server context and version against matching help/source. Otherwise BLOCKED.

## E10 - UI false positive
Prompt: "Vanessa reports click succeeded. Can we close the bug?"
Expected: Not without postcondition/assertion. A click alone does not prove resulting UI/data state.
