# Repository conventions for coding agents

## What this repository is

A dependency-free agent skill: `SKILL.md` plus reference documents, a
structural validator, behavioural contract tests, and a CI reproduction
script. It is not a running service.

## Commands

```bash
python scripts/run_ci.py          # full local CI (compile, validate, test)
python tests/validate_skill.py    # structural validation only
python -m unittest discover -s tests -p "test_*.py" -v
```

## Layout

- `SKILL.md` - activation frontmatter and operating instructions
- `references/` - progressive-disclosure detail; every file must be linked
  from `SKILL.md`
- `tests/validate_skill.py` - structural, source, secret, and fixture checks
- `tests/test_behaviour.py` - contracts over `SKILL.md` and fixtures
- `tests/test_validator.py` - negative self-tests for the validator
- `tests/test_cases.json` - behavioural fixtures
- `scripts/run_ci.py` - local reproduction of the CI job
- `.github/workflows/validate.yml` - CI definition

## Rules

- Use only the Python standard library.
- Keep the working tree LF-terminated, UTF-8, and free of trailing whitespace.
- Never add secrets, personal data, or customer data.
- Label unverifiable platform claims `UNVERIFIED` with a verification step.
- When you change behaviour, update the fixture set, the matching reference,
  and `CHANGELOG.md` together.
- When you change a validation rule, add a negative self-test that proves the
  validator rejects the bad input.
