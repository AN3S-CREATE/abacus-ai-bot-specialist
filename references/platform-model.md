# Verified Abacus.AI platform model

Last reviewed: 2026-12-02.

## Supported concepts used by this skill

- The Developer Platform supports Custom Chatbots, AI agents/workflows, datasets, feature groups, notebooks, document retrievers, models, deployments, monitors, and pipelines.
- AI Workflows support `AUTONOMOUS`, `FORM_SUBMIT`, and `CONVERSATIONAL` interfaces in the current Python SDK guide.
- A workflow is built from Python functions, `WorkflowGraphNode` objects, a `WorkflowGraph`, and an agent interface.
- Workflow functions must include their imports inside the function body because they are serialised and run in isolated environments.
- Conversational workflows can use chat history and document retrieval. Official guidance says a Custom Chatbot is sufficient for most standard conversational cases.
- Autonomous workflows use a Loop Node and run per user. User connector authorisation is user-scoped, and each user controls their own subscription.
- RouteLLM is OpenAI-compatible. The supported pattern derives the organisation-specific `/v1` base URL from `ApiClient.get_api_endpoint().predict_endpoint`; do not hard-code the self-serve host for enterprise accounts.
- Inside Abacus.AI-hosted environments, the SDK can initialise `ApiClient()` without explicitly passing a key. Outside the platform, use an API key from the API Keys Dashboard through a secure runtime mechanism.

## Official sources

- Developer Platform overview: https://<scrubbed-url-domain>/help/developer-platform/introduction
- AI Workflows use case: https://<scrubbed-url-domain>/help/developer-platform/useCases/AI_AGENTS
- AI Workflows Python SDK: https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows
- Conversational workflows: https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows/conversational
- Autonomous workflows: https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows/autonomous
- Combined workflows: https://<scrubbed-url-domain>/help/python-sdk/genai/ai-workflows/combined
- RouteLLM invocation: https://<scrubbed-url-domain>/help/python-sdk/genai/calling-llms
- Python SDK getting started: https://<scrubbed-url-domain>/help/python-sdk/getting-started

## Verification rule

Documentation and UI can change. Before shipping code, re-open the relevant official page and verify imports, signatures, enum values, templates, and deployment steps. For an SDK method not present in the cited guide, use IDE completion, the official SDK reference, or documented `client.suggest_abacus_apis(...)`. Do not guess.
