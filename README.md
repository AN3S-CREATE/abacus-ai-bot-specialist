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
- `tests/test_cases.json` — baseline behavioural validation cases
- `tests/validate_skill.py` — structural, source, secret, link, and test-fixture checks

## Validate

```bash
python tests/validate_skill.py
python -m py_compile tests/validate_skill.py
```

## Documentation policy

Official Abacus.AI documentation is authoritative. Examples use placeholders for project, model, deployment, retriever, and connector identifiers. Live model IDs and account-specific values must be discovered at runtime or verified in current official documentation. Unverified capabilities must be labelled `UNVERIFIED`, with a concrete verification step.
