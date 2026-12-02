# Abacus.AI Bot Specialist Skill

A production-oriented agent skill for designing, building, evaluating, deploying, troubleshooting, and improving Abacus.AI Custom Chatbots, AI Workflows, and coordinated bot teams.

## Structure

- `SKILL.md` — activation metadata and operating instructions
- `references/platform-model.md` — verified product concepts and documentation map
- `references/architecture.md` — surface selection, workflow, and team patterns
- `references/security-observability.md` — production safeguards and operations
- `references/troubleshooting.md` — diagnostic runbook
- `references/examples.md` — safe implementation patterns
- `tests/validate_skill.py` — structural and hygiene checks

## Validate

```bash
python tests/validate_skill.py
```

## Documentation policy

Official Abacus.AI documentation is authoritative. Examples intentionally use placeholders for project, model, deployment, retriever, and connector identifiers. Live model IDs and account-specific hosts must be discovered at runtime or verified in the current official documentation.
