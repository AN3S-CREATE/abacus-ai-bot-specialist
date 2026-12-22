<div align="center">

<img src="assets/readme/hero.png" alt="AN3S hero banner: the AN3S wordmark over a neon starfield, titled Abacus.AI Bot Specialist, with counts of 6 reference documents, 10 behavioural contracts, 17 tests passing and 0 runtime dependencies." width="100%">

</div>

# Abacus.AI Bot Specialist

<div align="center">

**Design the bot. Prove the workflow. Operate the outcome.**

A production-oriented AN3S agent skill for Abacus.AI Custom Chatbots, AI Workflows and coordinated bot teams.

<p>
  <a href="https://github.com/AN3S-CREATE/abacus-ai-bot-specialist/actions/workflows/validate.yml"><img alt="Validate skill" src="https://github.com/AN3S-CREATE/abacus-ai-bot-specialist/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <img alt="Version 1.0.0" src="https://img.shields.io/badge/VERSION-1.0.0-fb49b6?style=for-the-badge&amp;labelColor=03041d">
  <img alt="Python 3.12 or newer" src="https://img.shields.io/badge/PYTHON-3.12%2B-48e1fd?style=for-the-badge&amp;labelColor=03041d">
  <img alt="Zero runtime dependencies" src="https://img.shields.io/badge/RUNTIME_DEPS-0-9020ca?style=for-the-badge&amp;labelColor=03041d">
  <img alt="MIT licence" src="https://img.shields.io/badge/LICENSE-MIT-fb49b6?style=for-the-badge&amp;labelColor=03041d">
  <img alt="Abacus.AI Developer Platform" src="https://img.shields.io/badge/ABACUS.AI-DEVELOPER_PLATFORM-2476f0?style=for-the-badge&amp;labelColor=03041d">
</p>

<p>
  <a href="#the-vision">Vision</a> &nbsp;·&nbsp;
  <a href="#key-features">Capabilities</a> &nbsp;·&nbsp;
  <a href="#architecture">Architecture</a> &nbsp;·&nbsp;
  <a href="#tech-stack">Stack</a> &nbsp;·&nbsp;
  <a href="#visual-experience">Inside</a> &nbsp;·&nbsp;
  <a href="#development-status">Status</a> &nbsp;·&nbsp;
  <a href="#getting-started">Run it</a> &nbsp;·&nbsp;
  <a href="#an3s-design-system">AN3S</a>
</p>

</div>

## The Vision

Most Abacus.AI bot projects do not fail because the model is weak. They fail at the boundaries: a connector authorised for the wrong user, an autonomous loop with no stop condition, a retrieval answer that hides its missing evidence, an approval that was assumed rather than requested.

Abacus.AI Bot Specialist exists to make those boundaries explicit before they become incidents. It is a working skill, not a brochure. An agent loads `SKILL.md`, selects the smallest supported Abacus.AI surface, writes an architecture brief, defines typed contracts, designs the evaluation set, and leaves with a deployment and rollback plan. Six reference documents carry the depth. A dependency-free validator and ten behavioural contracts keep the repository honest.

The AN3S position is that strategy and chaos are both inputs. The method is to name the uncertainty, gate the irreversible step, and measure the outcome rather than the latency.

## Overview

| | |
| --- | --- |
| **What it is** | A dependency-free agent skill: `SKILL.md`, six reference documents, a structural validator, behavioural contracts and CI. |
| **What it is not** | Not a hosted service, SDK wrapper, model or chatbot. It ships no runtime and calls no language model. |
| **Who it serves** | Solution architects, developers, security and privacy reviewers, and AI agents working on Abacus.AI deployments. |
| **Entry point** | `SKILL.md` |
| **Version** | 1.0.0, dated 2026-12-22 in `CHANGELOG.md` |
| **Delivery** | The repository itself. There is no build artefact. |

The skill routes a requirement to the smallest supported surface: a **Custom Chatbot** for standard document-grounded conversation, a **CONVERSATIONAL** AI Workflow for custom nodes or tool orchestration, **FORM_SUBMIT** for structured processing, **AUTONOMOUS** for scheduled work, or a combined conversational/form workflow.

## Key Features

| Capability | What you get |
| --- | --- |
| **Surface selection and architecture brief** | A justified choice among Custom Chatbot, `CONVERSATIONAL`, `FORM_SUBMIT`, `AUTONOMOUS` or combined, plus goals, non-goals, trust boundaries, data flow, approval points and `UNVERIFIED` items. |
| **Bot teams and typed handoffs** | One accountable coordinator, specialists added only for a different source, permission, output contract, rubric or cadence, and a handoff contract with inputs, evidence, constraints, return shape, error shape and trace ID. |
| **Workflow and prompt contracts** | Per-node schemas, timeouts, retries, idempotency keys, redacted logging fields, self-contained Python functions, structured output and untrusted-data rules. |
| **Evaluation and release gates** | A versioned test set covering happy paths, ambiguity, missing evidence, stale sources, injection, permission failures, connector failures, replays and approval bypass, with metrics and project-owned thresholds. |
| **Deployment and operations** | Environment separation, runtime secrets, connector scope checks, canary or limited audience, rollback plan, rate guardrails, and a continuous-improvement loop that feeds failures back into regression tests. |
| **Security, privacy and observability** | Least privilege, prompt-injection defences, data-protection regime questions, threat tests, a recommended event shape and outcome-based metrics. |
| **Diagnostics and examples** | A runbook for authentication, connectors, node imports, retrieval, grounding and runaway autonomy, plus safe implementation patterns. |
| **Self-validating repository** | A structural validator, ten behavioural fixtures, negative self-tests that prove the validator can fail, and CI on Ubuntu and Windows with Python 3.12 and 3.14. |

The skill hard-fails when an endpoint, SDK method, model ID, UI field, connector or limit is presented as fact without support; a secret appears in an artefact; a side effect lacks approval, idempotency or rollback; a team lacks one coordinator or a typed handoff; retrieval can hide missing evidence; there is no test plan or rollback for production; or autonomous work has no owner, stop control or failure notification.

## Architecture

The repository is a small layered system. `SKILL.md` is the only activation surface. References are loaded on demand. Tests prove that the activation surface and the fixtures stay aligned.

```mermaid
flowchart TB
    subgraph activation["Activation"]
        S["SKILL.md"]
    end
    subgraph depth["Progressive disclosure · references/"]
        P["platform-model.md"]
        A["architecture.md"]
        E["evaluation.md"]
        O["security-observability.md"]
        T["troubleshooting.md"]
        X["examples.md"]
    end
    subgraph proof["Evidence · tests/"]
        F["test_cases.json"]
        B["test_behaviour.py"]
        V["test_validator.py"]
        D["validate_skill.py"]
    end
    R["scripts/run_ci.py"]
    C[".github/workflows/validate.yml"]

    S --> P
    S --> A
    S --> E
    S --> O
    S --> T
    S --> X
    F --> B
    F --> D
    D --> V
    R --> D
    R --> B
    R --> V
    C --> R
```

| Layer | Files | Responsibility |
| --- | --- | --- |
| **Activation** | `SKILL.md` | Frontmatter that declares when the skill activates, operating principles, intake, surface selection, build process, output contract and pre-ship hard fails. |
| **Depth** | `references/*.md` | Platform facts, architecture patterns, evaluation design, security and observability, diagnostics and worked examples. Read in a documented order. |
| **Proof** | `tests/*` | Structural validation, behavioural contracts over the skill and fixtures, and negative self-tests over throwaway copies. |
| **Automation** | `scripts/run_ci.py`, `.github/workflows/validate.yml` | One command reproduces the CI job locally; the workflow runs it across an OS and Python matrix. |
| **Governance** | `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `LICENSE` | Conventions for agents and people, private vulnerability reporting, release history and licence. |

## Tech Stack

| Layer | Technology | Notes |
| --- | --- | --- |
| **Skill format** | Markdown with YAML frontmatter | `name` and `description` stay within 64 and 1024 characters. |
| **Contracts** | JSON fixtures and `unittest` | Ten cases across nine categories; 17 tests in the local suite. |
| **Runtime** | Python 3.12 or newer | Standard library only. No virtual environment is required to validate. |
| **Validation** | Custom Python validator | Required files, frontmatter, internal references, Markdown links and hygiene, secret patterns, source map, fixtures and the CI contract. |
| **CI** | GitHub Actions | SHA-pinned actions, least-privilege `contents: read`, concurrency control, a five-minute timeout, and a matrix of Ubuntu and Windows against Python 3.12 and 3.14. |
| **Diagrams** | Mermaid | Rendered natively by GitHub. |
| **Dependencies** | None | No package manager, lockfile, database or container configuration. |
| **Data** | Files only | No network calls, telemetry or model invocation in the test suite. |

Local verification for this README was on Windows with Python 3.14.5. The repository itself requires only Python 3.12+ and Git.

## Visual Experience

There are no application screenshots, by design. This repository has no runnable interface: no server, no page, and no CLI of its own. The only executable surface is the validation suite. What follows is real output, not a mock-up.

```text
$ python tests/validate_skill.py
VALIDATION PASSED
Checked 19 required files, 6 reference documents, 10 behavioural fixtures, 24 text files for secret patterns, Markdown hygiene, internal links, the source map, and the CI contract.
```

```text
$ python -m unittest discover -s tests -p "test_*.py" -v
...
Ran 17 tests in 6.722s

OK

$ python scripts/run_ci.py
...
LOCAL CI PASSED in 8.3s
```

The omitted lines are the individual test names. Timings come from one local Windows run and vary by machine.

| If you need | Read |
| --- | --- |
| The platform concepts and official source map | [`references/platform-model.md`](references/platform-model.md) |
| Surface selection, single-bot and team patterns | [`references/architecture.md`](references/architecture.md) |
| Test-set design, metrics and release procedure | [`references/evaluation.md`](references/evaluation.md) |
| Security baseline, privacy regimes and observability | [`references/security-observability.md`](references/security-observability.md) |
| A failure runbook | [`references/troubleshooting.md`](references/troubleshooting.md) |
| Code patterns and typed handoffs | [`references/examples.md`](references/examples.md) |
| The operating contract and output shape | [`SKILL.md`](SKILL.md) |

## How It Works

The skill runs as a structured conversation that produces artefacts, not as a service.

```mermaid
flowchart LR
    G["Goal and constraints"] --> I{"Intake: is a blocker missing?"}
    I -- yes --> Q["Ask only for the blocker"]
    Q --> I
    I -- no --> S["Select the smallest supported surface"]
    S --> AB["Architecture brief"]
    AB --> BT["Bot or team design"]
    BT --> W["Workflow nodes and prompts"]
    W --> EV["Evaluation plan and release gate"]
    EV --> DP["Deployment, rollback and canary"]
    DP --> OB["Observability and improvement loop"]
    OB -.-> W
```

| Stage | What the skill does |
| --- | --- |
| **Intake** | Asks only for missing blockers: users, outcome, interface, sources, connectors, actions, sensitivity, volume, quality, owners. States assumptions otherwise. |
| **Surface** | Chooses the smallest supported Abacus.AI surface and records why. |
| **Architecture brief** | Goal, non-goals, selected surface, boundaries, trust model, data flow, approval points, assumptions. |
| **Design** | Bot or team roles, typed handoffs, per-node contracts, prompts, schemas, error shapes and retry policy. |
| **Evaluation** | Representative cases, expected and prohibited behaviour, metrics, thresholds as project policy, regression on every change. |
| **Deployment** | Environment separation, secrets, connector scope, smoke test, rollback, owner, guardrails, canary. |
| **Operate** | Redacted traces, root-cause labels, the smallest fix, regression, normal gate, KPI and rollback trigger. |

Every specialist handoff uses the same shape:

```text
TO: <role>
TASK: <single outcome>
INPUTS: <typed fields>
EVIDENCE: <source identifiers or excerpts>
CONSTRAINTS: <policy, time, cost>
RETURN: <typed result>
ERROR: <code, safe message, retryable true|false>
TRACE: <correlation id>
```

The output contract uses only the sections a request needs: recommendation, assumptions and unverified items, architecture, roles and handoffs, build steps, implementation example, evaluation plan, security and permissions, deployment and rollback, observability and improvement loop, troubleshooting, and next action.

Running the tests does not send data anywhere. There are no network calls, no telemetry and no model calls. The code in `references/examples.md` is documentation for systems you would deploy elsewhere; this repository does not execute it.

## Engineering Decisions

**Progressive disclosure over one giant prompt.** `SKILL.md` stays under 10 KB and carries the operating rules; the six references carry depth and are read on demand. The trade-off is that the agent must follow required reading, so the order is named explicitly.

**Dependency-free by contract.** Runtime and test code use only the Python standard library. The trade-off is no `pytest`, no rich terminal formatting and no third-party linter, in exchange for portability to any CPython 3.12+ environment.

**Fixtures are executable behaviour.** Each JSON case names required and prohibited behaviour plus patterns that must exist in `SKILL.md`. The trade-off is that this proves the guidance is encoded, not that a model follows it. Live evaluation remains out of scope here.

**A validator must be able to fail.** The self-tests tamper with throwaway copies: missing files, wrong frontmatter, fake secrets, duplicate fixture IDs, CRLF endings, broken references, unbalanced fences and unpinned actions. The trade-off is that every new rule needs a negative test.

**Official documentation is authoritative; `UNVERIFIED` is a first-class state.** The platform model records a source map and a review date. The trade-off is that platform facts age, and the review date is the signal to revisit them.

**Least privilege and a pinned supply chain.** CI declares `contents: read`, cancels superseded runs, sets a timeout and pins every action to a commit SHA. The trade-off is that updates arrive as Dependabot pull requests rather than floating tags.

**Cross-platform by construction.** Code uses `pathlib`, explicit UTF-8 and LF normalisation, with no POSIX-only shell assumptions. The trade-off is that some platform-native conveniences are deliberately avoided.

## Development Status

| State | What it covers |
| --- | --- |
| **Implemented** | Version 1.0.0: six reference documents, the full operating contract, the structural validator, ten behavioural fixtures, 17 tests, CI, and the governance set. |
| **Verified** | `python scripts/run_ci.py` passed locally on Windows with Python 3.14.5: validation passed and 17 tests ran OK. The workflow is defined for Ubuntu and Windows on Python 3.12 and 3.14. Remote run status is shown by the CI badge, not asserted here. |
| **Limited** | End-to-end response quality is not measured in this repository. The contracts are deterministic and do not call a language model. |
| **Planned** | No roadmap is recorded. The `Unreleased` section of `CHANGELOG.md` is empty. |
| **Experimental** | None recorded. |

`main` is always releasable. Notable changes are recorded in `CHANGELOG.md`, and the project follows Semantic Versioning.

## Technical Debt and Risks

| Area | Finding | Evidence | Priority | Recommendation |
| --- | --- | --- | --- | --- |
| **Response quality** | Contracts assert that required phrases exist in `SKILL.md`, not that a deployed assistant follows them. | `tests/test_behaviour.py` docstring; live evaluation declared out of scope | **High** | Run an end-to-end evaluation against a deployed Abacus.AI assistant before relying on the skill in production. |
| **Platform drift** | Platform claims are dated and Abacus.AI documentation changes. | `references/platform-model.md` (`Last reviewed: 2026-12-02`) | **Medium** | Re-open the source map and update the review date before each release. |
| **Adversarial coverage** | Ten fixtures cover nine categories, but injection and autonomy have one case each and there are no multi-turn cases. | `tests/test_cases.json` | **Medium** | Add multi-turn injection, unsafe tool arguments, partial team failure and replay cases. |
| **HTML link checking** | The validator checks Markdown `[]()` links, not `src` or `href` attributes in inline HTML, which this README uses for images and badges. | `tests/validate_skill.py` (`check_markdown_links`) | **Low** | Add an asset-reference check with a negative self-test. |
| **Secret scanning** | Scanning is limited to a suffix allow-list, so SVG and other brand assets are not inspected. | `tests/validate_skill.py` (`TEXT_SUFFIXES`, `check_secrets`) | **Low** | Extend the scan if untrusted assets enter the repository. |
| **Static analysis** | CI byte-compiles and runs tests but does not lint or type-check. | `.github/workflows/validate.yml` | **Low** | Add a linter or type checker to CI while keeping runtime dependencies at zero. |
| **Release tags** | Version 1.0.0 is recorded in the changelog, but no tag exists on `origin`. | `CHANGELOG.md`; `git ls-remote --tags origin` returned none on 2026-12-22 | **Low** | Tag the release as described in `CONTRIBUTING.md`. |

The strongest control is structural: the validator is itself tested against the failures it claims to catch.

## Getting Started

**Requirements:** Python 3.12 or newer, Git, and no third-party packages.

```bash
git clone https://github.com/AN3S-CREATE/abacus-ai-bot-specialist.git
cd abacus-ai-bot-specialist
```

There is no install step, package manager, build command or environment file.

**Run the full local CI:**

```bash
python scripts/run_ci.py
```

**Run a stage alone:**

```bash
python tests/validate_skill.py
python -m unittest discover -s tests -p "test_*.py" -v
```

**Use the skill:** load `SKILL.md` as the entry point. Its frontmatter declares when it activates, and its body declares the required reading order. The references are read on demand; nothing else is installed or configured.

**Configuration:** none is required for this repository. If you adapt the examples to a real Abacus.AI project, keep credentials in the runtime secret mechanism, never in prompts, source, examples or logs. The documented placeholder contract is:

```text
ABACUS_API_KEY=<runtime secret; never commit>
ABACUS_PROJECT_ID=<verified project id>
ABACUS_MODEL_ID=<verified workflow/model id>
ENVIRONMENT=dev|test|prod
```

## Development and Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before opening a pull request. For a security report, follow [`SECURITY.md`](SECURITY.md) and use private vulnerability reporting instead of a public issue.

| Rule | Why |
| --- | --- |
| **Zero dependencies** | If a few lines of standard library solve it, do not add a package. |
| **No secrets** | Never add real keys, tokens, customer data or personal data. Use placeholders. |
| **Verify platform claims** | If current official documentation cannot confirm a feature, endpoint, model ID, connector, parameter, limit or UI label, label it `UNVERIFIED` with a verification step. |
| **Keep references reachable** | Every file in `references/` must be linked from `SKILL.md`. |
| **Add a fixture for new behaviour** | Safety, grounding, permission, evaluation and reliability requirements belong in `tests/test_cases.json`. |
| **Keep it portable** | Use `pathlib`, explicit UTF-8 and LF endings. Do not rely on a POSIX-only shell in Python code. |
| **Update the record** | Add user-visible changes to `CHANGELOG.md` and update the affected reference in the same change. |

The pull request template asks for the type of change, local CI confirmation, a secret and personal-data check, a fixture for new behaviour, verified or `UNVERIFIED` platform claims, and a changelog entry. Releases move `Unreleased` entries under a version and date, confirm green CI, then tag the commit. Coding agents should also read [`AGENTS.md`](AGENTS.md).

## AN3S Design System

The AN3S relationship here is brand-level, not a runtime dependency. The README is an AN3S surface; the skill is an Abacus.AI specialist.

| Surface | How AN3S is applied | Evidence |
| --- | --- | --- |
| **This README** | Hero rendered from the AN3S palette and type rules: `deep-space`, `pink` leading, `cyan` answering, `violet` between them, Montserrat 300/800 contrast, one Halo. The official wordmark is used unchanged. | `assets/readme/hero.png`, `assets/brand/` |
| **Voice** | The name is written AN3S, with the numeral 3. Short declaratives, no emoji, no exclamation marks. | This file, `SKILL.md` |
| **The project** | No AN3S token file, React component or web export is imported at runtime. The project's subject is Abacus.AI. | No dependencies |
| **Brand source** | The current design system is the authority for colour, type, spacing and logo use. | [AN3S-CREATE/an3s-design-system](https://github.com/AN3S-CREATE/an3s-design-system) |

The design system has one dark theme by design, so the hero stays dark under both GitHub themes. Prose follows the reader's GitHub theme.

## Project Impact

- **Technical:** turns platform knowledge into reviewable architecture, typed contracts and release gates instead of scattered prompt tips.
- **Operational:** one command reproduces the CI job, and the workflow runs it on Ubuntu and Windows with a least-privilege, SHA-pinned supply chain.
- **Strategic:** a portable AN3S reference for Abacus.AI work that outlives any single bot deployment or model choice.
- **Not claimed:** adoption, accuracy, cost or latency improvements. No live evaluation has been run in this repository, so none is asserted.

## License and Ownership

The repository contents are released under the MIT License. See [`LICENSE`](LICENSE). Copyright (c) 2026 The abacus-ai-bot-specialist authors.

The AN3S name, wordmark, mark and brand assets belong to AN3S / Andries Liebenberg and are governed by the [AN3S Design System](https://github.com/AN3S-CREATE/an3s-design-system) brand book. The MIT licence covers this repository's code and documentation; it does not grant rights to the AN3S brand. Montserrat is not redistributed here; the hero was rendered with it from Google Fonts.

Abacus.AI is a third-party platform. Its SDK and services are not redistributed in this repository, and its own terms apply. The guidance here is not legal advice; privacy-regime decisions belong with an organisation's privacy owner.

<img src="assets/readme/divider.svg" alt="" width="100%">

<div align="center">

<img src="assets/brand/an3s-wordmark.svg" alt="AN3S" width="300">

**Fueling growth at the intersection of Strategy, Chaos, and Experimental Tech.**

Strategic Development & Growth Advisor for Intelligent Businesses

<a href="https://github.com/AN3S-CREATE">GitHub</a> &nbsp;·&nbsp; <a href="https://github.com/AN3S-CREATE/an3s-design-system">Design System</a> &nbsp;·&nbsp; <a href="https://github.com/AN3S-CREATE/abacus-ai-bot-specialist">Repository</a>

<sub>README hero rendered from the AN3S Design System palette and type rules. No application screenshots are shown because this repository has no runnable interface.</sub>

</div>
