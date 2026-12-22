# Contributing

## Requirements

- Python 3.12 or newer (CI pins 3.12; 3.14 is also exercised)
- Git
- No third-party Python packages

## Before you start

Read `SKILL.md` to understand the behaviour the references must support.
Official Abacus.AI documentation is authoritative for platform facts.

## Development loop

```bash
python scripts/run_ci.py
```

This runs the same three stages as the GitHub Actions workflow: byte-compile
the test modules, run the structural validator, and run the unit and
behavioural contract tests.

To run a stage alone:

```bash
python tests/validate_skill.py
python -m unittest discover -s tests -p "test_*.py" -v
```

## Rules

1. **Zero dependencies.** Runtime and test code use only the Python standard
   library. Do not add a package to fix a problem a few lines of stdlib can
   solve.
2. **No secrets.** Never add real keys, tokens, customer data, or personal
   data. Use placeholders such as `<runtime secret>`.
3. **Verify platform claims.** If a feature, endpoint, model ID, connector,
   parameter, limit, or UI label cannot be verified in current official
   documentation, label it `UNVERIFIED` and give a verification step.
4. **Keep references reachable.** Every file in `references/` must be linked
   from `SKILL.md`.
5. **Add a fixture for new behaviour.** Safety, grounding, permission,
   evaluation, and reliability requirements belong in `tests/test_cases.json`
   with `must`, `must_not`, and skill patterns that actually exist in
   `SKILL.md`.
6. **Keep it portable.** Use `pathlib`, explicit UTF-8 encodings, and LF line
   endings. Do not rely on a POSIX-only shell in Python code.
7. **Update the record.** Add user-visible changes to `CHANGELOG.md` and update
   the affected reference document in the same change.

## Pull requests

- Keep a pull request focused on one concern.
- Describe what changed, why, and how you validated it.
- Confirm `python scripts/run_ci.py` passes locally.
- Never force-push over review history on a shared branch.

## Reviewing platform references

`references/platform-model.md` carries a `Last reviewed:` date. Re-open the
official pages in its source map whenever you change a platform claim, update
the date, and note anything you could not confirm as `UNVERIFIED`.

## Releases

`main` is always releasable. To cut a release:

1. Move the `Unreleased` entries in `CHANGELOG.md` under a new version and
   date, following Semantic Versioning.
2. Confirm the CI workflow is green on the commit.
3. Tag the commit `v<version>` and push the tag.

There is no build artefact: the repository itself is the deliverable.
