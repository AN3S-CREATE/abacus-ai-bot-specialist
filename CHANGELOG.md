# Changelog

All notable changes to this repository are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-12-22

### Added

- Production-readiness baseline for the Abacus.AI Bot Specialist skill:
  MIT licence, security policy, contribution guide, agent conventions,
  changelog, editor configuration, and LF line-ending policy.
- Structural validator covering frontmatter, required files, internal
  references, secret patterns, Markdown hygiene, source map, CI contract, and
  behavioural fixture integrity.
- Negative self-tests that prove the validator fails on tampered repositories.
- Expanded behavioural contracts covering grounding, approval, connector
  scope, prompt injection, autonomous safety, handoffs, deployment, and
  observability.
- GitHub Actions workflow pinned by commit SHA, with a cross-platform and
  multi-version Python matrix, concurrency control, and least-privilege
  permissions.

### Changed

- `scripts/run_ci.py` now reports labelled stages, elapsed time, timeouts, and
  clean failure diagnostics instead of raising a traceback.
- Repository documentation now records requirements, testing layers,
  versioning, and the documentation-verification policy.
