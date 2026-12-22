# Security policy

## Supported versions

The `main` branch is the supported version. There are no long-lived release
branches; fixes land on `main`.

## Reporting a vulnerability

Do **not** open a public issue for a security problem.

Use GitHub's private vulnerability reporting:

1. Open the repository's **Security** tab.
2. Select **Report a vulnerability**.
3. Include the affected file or workflow, a minimal reproduction, impact,
   and a redacted proof of concept.

Never include real API keys, tokens, customer data, or personal data in a
report. Redact them and describe how to reproduce instead.

We aim to acknowledge a report within three business days and to share an
assessment or remediation plan within ten. These are targets, not a warranty.

## Scope

In scope:

- Secrets or credentials committed to the repository or its history
- Prompt-injection or approval-bypass weaknesses in the guidance that could
  cause an agent to take an unsafe action
- Supply-chain risks in `.github/workflows/`
- Malicious or unsafe content in reference documents, examples, or fixtures
- Vulnerabilities in the validation and test scripts

Out of scope:

- Vulnerabilities in Abacus.AI itself (report them to Abacus.AI)
- Vulnerabilities in a downstream workflow that merely follows this skill
  without adapting the guidance to its own permissions and approval model
- General documentation inaccuracies (open a normal issue)

## Handling data

This repository contains documentation and test fixtures only; it does not
collect, store, or transmit personal data. The skill's guidance does cover
systems that process personal data, so see `references/security-observability.md`
for the privacy baseline that applies to those systems.
