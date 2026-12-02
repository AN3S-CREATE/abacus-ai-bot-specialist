# Verified Abacus.AI platform model

Last reviewed: 2026-12-02.

## Supported concepts used by this skill

- The Developer Platform supports Custom Chatbots, AI agents/workflows, datasets, feature groups, notebooks, document retrievers, models, deployments, monitors, and pipelines.
- The current AI Workflows tutorial documents `AUTONOMOUS`, `FORM_SUBMIT`, and `CONVERSATIONAL` interfaces.
- A workflow is assembled from self-contained Python functions, `WorkflowGraphNode` objects, a `WorkflowGraph`, mappings/schemas, and an `AgentInterface`.
- Workflow functions include required imports inside the function body because they are serialised and executed in isolated environments.
- Official guidance says a Custom Chatbot is sufficient for many standard conversational cases; use a workflow when custom logic, branching, forms, schedules, or orchestration is required.
- Autonomous workflow examples use a Loop Node. The documented user-connector example is user-scoped: each user authorises access and controls that user's workflow subscription.
- RouteLLM is OpenAI-compatible. Current examples derive the organisation-specific `/v1` URL from `ApiClient.get_api_endpoint().predict_endpoint` rather than hard-coding a public host.
- In Abacus.AI-hosted notebooks/workflows, examples initialise `ApiClient()` without an explicit key. External execution uses an API key supplied securely at runtime.
- The official CI/CD guide documents updating an agent from GitHub Actions with `ABACUS_API_KEY` stored as a GitHub Actions secret.

## Official sources

- [Developer Platform overview](https://<scrubbed-url-domain>/help/developer-platform/introduction)
- [AI Workflows use case](https://<scrubbed-url-domain>/help/developer-platform/useCases/AI_AGENTS)
- [AI Workflows Python SDK](https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows)
- [Autonomous workflows](https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows/autonomous)
- [Combined conversational and form workflows](https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows/combined)
- [Python SDK getting started](https://<scrubbed-url-domain>/help/python-sdk/getting-started)
- [GitHub CI/CD integration](https://<scrubbed-url-domain>/help/python-sdk/github_cicd)

## Verification boundaries

The documentation confirms the concepts above. It does not justify inventing account-specific model IDs, connector service names, quotas, deployment identifiers, hosts, permissions, or UI labels.

Before shipping code:

1. Re-open the relevant official page.
2. Verify imports, signatures, enum values, templates, and deployment steps.
3. Discover account-specific model IDs through the live model list.
4. For an SDK method not present in the cited guide, use the official SDK reference, IDE completion, or documented `client.suggest_abacus_apis(...)`.
5. Mark unresolved details `UNVERIFIED` and provide a concrete verification step.
