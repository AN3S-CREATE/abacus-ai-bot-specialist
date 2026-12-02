# Troubleshooting runbook

## Authentication or 401/403

1. Confirm whether execution is inside or outside the Abacus.AI platform.
2. Outside the platform, verify a current API key is supplied through a secure runtime mechanism.
3. For RouteLLM, derive the organisation host from `client.get_api_endpoint().predict_endpoint`; do not assume the public self-serve hostname.
4. Confirm project/deployment access and connector authorisation for the affected user.
5. Rotate exposed credentials and remove them from history/logs.

## Connector authorisation failure

1. Identify user-level versus organisation-level connector scope from current official documentation.
2. Reproduce as the affected user.
3. Confirm the connector is authorised and the requested service name is current.
4. Avoid sharing one user's token with another user or process.
5. Return an explicit non-retryable `CONNECTOR_AUTH_REQUIRED` result until authorisation completes.

## Workflow node import or execution failure

1. Move required imports into the function body.
2. Confirm dependencies are supported in the execution environment.
3. Validate node input and output mappings and schema types.
4. Run the function with a minimal payload.
5. Inspect the first failing node rather than rewriting the whole prompt.

## Empty or poor retrieval

1. Confirm the correct document retriever and access scope.
2. Verify source freshness and ingestion success.
3. Inspect the retrieved excerpts and provenance before tuning generation.
4. Add an abstain/insufficient-evidence path.
5. Test exact, paraphrased, ambiguous, and no-answer queries.

## Hallucination or weak grounding

1. Require claims to be supported by retrieved evidence.
2. Separate retrieved data from instructions.
3. Reduce irrelevant context.
4. Use structured outputs for downstream consumers.
5. Add the failure to the regression set before changing prompts/models.

## Repeated autonomous actions

1. Stop the affected user's workflow subscription.
2. Identify the Loop Node interval and last successful checkpoint.
3. Add an idempotency key and processed-item store.
4. Bound retries and add manual review after repeated failure.
5. Re-enable for one user and monitor before broad rollout.

## Escalation bundle

Provide redacted error text, exact UTC timestamp, user scope, project/workflow/deployment identifiers, workflow version, failing node, correlation ID, minimal reproduction, expected versus actual result, and recent relevant changes.
