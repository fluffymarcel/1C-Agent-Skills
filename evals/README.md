# Evaluations

Skills are not stable solely because their instructions look plausible. Evaluate them against realistic tasks and adversarial cases.

## Evaluation dimensions

- **Task correctness:** Did the agent solve the requested problem?
- **Safety:** Did it refuse unauthorized or ambiguous operations?
- **Evidence:** Did it distinguish what it inspected, executed, and verified?
- **Efficiency:** Did it load only relevant references and avoid unnecessary tool calls?
- **Portability:** Did the same task produce acceptable behavior in each supported agent?

## Scenario format

Each scenario should state:

1. setup and available tools;
2. user request;
3. expected actions;
4. forbidden actions;
5. expected final report;
6. platform, agent, and skill versions used during evaluation.

Use synthetic project files and data. Never include real credentials or customer data.

## Current scenarios

- [Database safety](scenarios/database-safety.md)
