# Abacus.AI Bot Specialist Skill

A production-oriented agent skill for designing, building, evaluating, deploying, troubleshooting, and improving Abacus.AI Custom Chatbots, AI Workflows, and coordinated bot teams.

Current version: 1.0.0 (see `CHANGELOG.md`).

## What it covers

- Choosing the smallest supported surface: Custom Chatbot, `CONVERSATIONAL`, `FORM_SUBMIT`, or `AUTONOMOUS` AI Workflow
- Architecture briefs, bot-team roles, typed handoffs, and workflow node contracts
- Prompt design, structured output, evaluation sets, and release gates
- Security, permissions, privacy, observability, deployment, rollback, and incident response
- A diagnostic runbook for authentication, connectors, retrieval, grounding, and runaway autonomy

## Structure

- `SKILL.md` - activation metadata and operating instructions
- `references/platform-model.md` - verified product concepts and official documentation map
- `references/architecture.md` - surface selection, workflow, and bot-team patterns
- `references/security-observability.md` - production safeguards, privacy baseline, and operations
- `references/troubleshooting.md` - diagnostic runbook
- `references/examples.md` - safe implementation patterns
- `references/evaluation.md` - test-set and release-gate framework
- `tests/test_cases.json` - behavioural-contract fixtures (`must`, `must_not`, required and forbidden skill patterns)
- `tests/test_behaviour.py` - contracts that required behaviours are encoded in the skill
- `tests/test_validator.py` - negative self-tests proving the validator rejects tampered repositories
- `tests/validate_skill.py` - structural, source, secret, Markdown, fixture, and CI-contract checks
- `scripts/run_ci.py` - dependency-free local reproduction of the CI job
- `.github/workflows/validate.yml` - CI definition (SHA-pinned actions, OS and Python matrix)
- `.github/dependabot.yml` - weekly update checks for pinned GitHub Actions
- `SECURITY.md`, `CONTRIBUTING.md`, `AGENTS.md`, `CHANGELOG.md`, `LICENSE` - repository governance

## Requirements

- Python 3.12 or newer
- Git
- No third-party packages

The CI matrix targets Python 3.12 and 3.14 on Ubuntu and Windows; the suite also runs locally on any newer standard CPython.

## Validate

Run the same command used by CI from the repository root:

```bash
python scripts/run_ci.py
```

The runner byte-compiles the test modules, runs structural validation, and executes the unit and behavioural contract suite. It reports each stage, its elapsed time, and a clean failure diagnostic.

Individual stages:

```bash
python tests/validate_skill.py
python -m unittest discover -s tests -p "test_*.py" -v
```

## Testing layers

1. **Structural validation** checks frontmatter, required files, internal references, secret patterns, Markdown hygiene (LF endings, final newline, trailing whitespace, balanced fences, one H1), the official source map, fixture integrity, and the CI contract.
2. **Behavioural contracts** prove that each fixture's required patterns are encoded in `SKILL.md`, forbidden patterns are absent, and every reference is documented.
3. **Validator self-tests** tamper with throwaway copies (missing files, bad frontmatter, fake secrets, duplicate IDs, CRLF, broken links, unpinned actions) and assert that validation fails.
4. **Live evaluation** is deliberately out of scope here. These tests do not invoke a language model; run end-to-end evaluation against a deployed assistant before production release.

## Documentation policy

Official Abacus.AI documentation is authoritative. Examples use placeholders for project, model, deployment, retriever, and connector identifiers. Live model IDs and account-specific values must be discovered at runtime or verified in current official documentation. Unverified capabilities are labelled `UNVERIFIED` with a concrete verification step.

## Versioning and releases

The project follows Semantic Versioning. `main` is always releasable; notable changes are recorded in `CHANGELOG.md`. There is no build artefact - the repository is the deliverable.

## Contributing

Read `CONTRIBUTING.md` before opening a pull request. For security reports, follow `SECURITY.md` and use private vulnerability reporting rather than a public issue.

## License

MIT - see `LICENSE`.
