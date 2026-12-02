# Abacus.AI Bot Specialist Skill

A production-oriented agent skill for designing, building, evaluating, deploying, troubleshooting, and improving Abacus.AI Custom Chatbots, AI Workflows, and coordinated bot teams.

## Structure

- `SKILL.md` — activation metadata and operating instructions
- `references/platform-model.md` — verified product concepts and official documentation map
- `references/architecture.md` — surface selection, workflow, and bot-team patterns
- `references/security-observability.md` — production safeguards and operations
- `references/troubleshooting.md` — diagnostic runbook
- `references/examples.md` — safe implementation patterns
- `references/evaluation.md` — test-set and release-gate framework
- `tests/test_cases.json` — deterministic behavioural-contract fixtures
- `tests/test_behaviour.py` — executable checks that required behaviours are encoded in the skill
- `tests/validate_skill.py` — structural, source, secret, and fixture checks
- `scripts/run_ci.py` — dependency-free local reproduction of the GitHub Actions validation job

## Validate

Run the same command used by CI from the repository root:

```bash
python scripts/run_ci.py
```

The runner compiles the test modules, runs structural validation, and executes the behavioural contract suite. It works with Python 3.12 and requires no third-party packages.

The executable behavioural tests verify that safety, grounding, connector-scope, and evaluation requirements are present in `SKILL.md`. They do not invoke a live model. Run separate end-to-end evaluation against a deployed assistant before production release.

## Documentation policy

Official Abacus.AI documentation is authoritative. Examples use placeholders for project, model, deployment, retriever, and connector identifiers. Live model IDs and account-specific values must be discovered at runtime or verified in current official documentation. Unverified capabilities must be labelled `UNVERIFIED`, with a concrete verification step.
