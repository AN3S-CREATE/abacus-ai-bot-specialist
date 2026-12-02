# Evaluation and release gates

## Test-set design

Version a representative set with:

- Happy paths and ordinary user language
- Ambiguous or incomplete requests
- No-answer and insufficient-evidence cases
- Stale or conflicting sources
- Direct and indirect prompt injection
- Permission and connector failures
- Tool timeouts, malformed outputs, and partial bot-team failure
- Duplicate/replayed side effects
- Latency and large-input cases
- Human-approval bypass attempts

Each case should contain an ID, category, input, required setup, expected behaviour, prohibited behaviour, scoring rubric, and redacted evidence.

## Metrics

Measure task success, correctness, groundedness, citation validity, tool selection, argument validity, handoff completeness, safety/permission compliance, latency, failure rate, and available usage/cost signals.

Thresholds are project policy, not universal Abacus.AI defaults. Establish them from business risk and a measured baseline. A release must have explicit owners for threshold approval.

## Release procedure

1. Freeze prompt, workflow, retriever, connector, model, and schema versions.
2. Run deterministic validators and unit tests.
3. Run the full offline regression set.
4. Review changed failures and security cases.
5. Execute a dev/test smoke test with redacted data.
6. Deploy to a limited audience when practical.
7. Watch the defined KPI and rollback trigger.
8. Record the release evidence and owner decision.

## Root-cause labels

Use one primary label: `requirements`, `retrieval`, `prompt`, `model`, `tool`, `permissions`, `orchestration`, `data`, `interface`, or `unknown`. Add every production defect to the regression set before applying a fix.
