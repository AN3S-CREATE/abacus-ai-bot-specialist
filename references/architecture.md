# Architecture patterns

## Surface decision

1. Start with a Custom Chatbot for standard document-grounded conversation.
2. Choose `CONVERSATIONAL` AI Workflow for custom node logic, conditional routing, non-standard retrieval, or tool orchestration.
3. Choose `FORM_SUBMIT` for structured user-triggered processing.
4. Choose `AUTONOMOUS` for scheduled/repeating work and add loop safety, ownership, and stop controls.
5. Choose a combined conversational/form workflow when structured collection should appear conditionally.

## Single bot pattern

Use one bot when a single source set, permission boundary, quality metric, and operating cadence can satisfy the job. Layers:

`Interface -> validation -> retrieval/tools -> reasoning -> response schema -> telemetry`

## Bot team pattern

Add a specialist only when one of these changes materially:

- Source or connector access
- Permission or approval boundary
- Output contract
- Evaluation rubric
- Cadence or failure policy

Recommended roles:

- Coordinator: validates the request, routes work, owns final output, and surfaces partial failure.
- Retrieval specialist: returns evidence plus provenance, never an unsupported final decision.
- Action specialist: performs one bounded action after approval and returns an audit receipt.
- Evaluator: runs offline/regression checks and must not silently alter production output.

Avoid circular delegation. Set a hop limit. A coordinator must return partial results with explicit failed roles rather than looping.

## State and context

- Keep authoritative mutable data in the source system.
- Pass minimum context through typed handoffs.
- Include correlation ID and provenance.
- Separate user conversation state from durable business state.
- Redact sensitive values before logs or evaluation datasets.

## Error contract

```json
{
  "ok": false,
  "error": {
    "code": "CONNECTOR_AUTH_REQUIRED",
    "message": "Authorise the required connector and retry.",
    "retryable": false,
    "source": "retrieval_node"
  },
  "trace_id": "<correlation-id>"
}
```

## Reliability patterns

- Validate at every boundary.
- Retry only transient failures with bounded backoff.
- Use idempotency keys for side-effecting calls.
- Use dead-letter or manual-review handling for repeated failure.
- Define timeouts per node and a workflow deadline.
- Degrade safely: say which evidence/tool is unavailable and avoid unsupported conclusions.
