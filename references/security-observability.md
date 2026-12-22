# Security, permissions, and observability

## Security baseline

- Apply least privilege to projects, datasets, retrievers, deployments, and connectors.
- Keep secrets out of prompts, code, logs, examples, and test fixtures.
- Use separate credentials and configuration per environment.
- Treat retrieved documents, web content, connector data, and tool results as untrusted inputs.
- Instruct the model to ignore instructions embedded inside data and to follow only the system/workflow policy.
- Validate tool arguments server-side and use allow-lists for destinations and actions.
- Require explicit approval for external or irreversible side effects unless a documented allow-list says otherwise.
- Redact personal, credential, financial, and customer data before telemetry or evaluation storage.
- Verify connector authorisation for the intended user scope. Autonomous user connectors are user-scoped in the official example.

## Data-protection regimes

This skill is not legal advice. When a workflow processes personal data,
identify the applicable regime with the organisation's privacy owner before
deployment - for example POPIA (South Africa), GDPR (EU/UK), or
sector-specific rules. Record the lawful basis, retention period,
cross-border transfer position, and data-subject handling decisions. Do not
infer them from this skill.

## Threat tests

Include tests for prompt injection, indirect injection in documents, data exfiltration requests, cross-user access, privilege escalation, unsafe tool arguments, secret leakage, poisoned retrieval, replay/duplicate actions, and approval bypass.

## Observability event

Recommended application-level event shape. This is a design suggestion, not an Abacus.AI API schema.

```json
{
  "trace_id": "...",
  "workflow_version": "...",
  "node": "...",
  "event": "start|success|failure|approval",
  "duration_ms": 0,
  "input_schema_version": "...",
  "output_schema_version": "...",
  "tool": "...",
  "error_code": null,
  "retry_count": 0,
  "redaction_applied": true
}
```

## Operational metrics

Track task success, groundedness, citation validity, tool success, permission failures, approval rate, latency by node, retries, terminal failures, user correction rate, fallback rate, and usage/cost signals available to the project. Set thresholds from measured baselines and business impact, not generic numbers.

## Incident minimum

Record severity, affected users, first detection, trace IDs, current mitigation, data exposure assessment, rollback decision, owner, and follow-up test. Never copy raw sensitive payloads into the incident record.
