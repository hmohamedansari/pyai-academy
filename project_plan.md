# Project Plan: PyAI Academy

## Vision
PyAI Academy is a website that teaches Python by having learners build real AI systems with modern tooling, not toy scripts. The curriculum integrates Python fundamentals with applied AI engineering using LangChain, LangGraph, and Langfuse.

## Accuracy Baseline (Verified April 13, 2026)
- LangChain v1 is the current API direction, with `langchain.agents.create_agent` as the standard agent entry point.
- LangGraph v1 is stability-focused and emphasizes durable execution, persistence, streaming, and human-in-the-loop orchestration.
- Langfuse supports LangChain/LangGraph tracing through callback-based integration and supports dataset-driven experiments for evaluation.

---

## Product Scope (Website)
- Interactive lessons that pair Python concepts with applied AI implementation.
- Built-in Python notebook/playground in every lesson (no local terminal required).
- Browser-based labs, project checkpoints, and capstone workspaces for each module.
- In-browser practical tests with one-click run, visible test cases, hidden grading cases, and instant feedback.
- Downloadable starter repos and solution branches.
- Progress tracking by module, with capstone milestones.
- "Freshness" badges on lessons showing last docs verification date.

---

## Curriculum Roadmap (Three Phases)

### Phase 1: Python + LangChain Foundations
Focus: Core Python, structured inputs/outputs, and first production-style agents.

- **Module 1: Python Basics Through Prompting**
  - **Python:** Variables, strings, functions, control flow.
  - **AI Tools:** Direct model calls, prompt templates.
  - **Project:** Prompt-driven web tutor in the built-in playground with guardrails and reusable templates.
  - **Practical Test:** Build a prompt template function and pass unit tests for input validation, guardrail filtering, and output format.

- **Module 2: Typed Python for AI Apps**
  - **Python:** Dataclasses, typing, validation with `pydantic`.
  - **AI Tools:** Structured output contracts and tool interfaces.
  - **Project:** A typed extraction pipeline that validates model responses.
  - **Practical Test:** Pass schema-validation and retry-behavior tests for malformed model outputs.

- **Module 3: LangChain v1 Agent Patterns**
  - **Python:** Modules, dependency injection, testing basics.
  - **AI Tools:** `create_agent`, middleware, tool error handling.
  - **Project:** A multi-tool assistant (calculator + retrieval + web call) with middleware-based safety checks.
  - **Practical Test:** Pass tests for tool selection, middleware enforcement, and fallback behavior on tool failure.

### Phase 2: LangGraph for Stateful Agent Workflows
Focus: Orchestration, state, reliability, and long-running flows.

- **Module 4: Graph-Based Agent Design**
  - **Python:** State modeling, pure functions, composability.
  - **AI Tools:** LangGraph Graph API and Functional API.
  - **Project:** Build a stateful research workflow with explicit nodes and edges.
  - **Practical Test:** Pass graph-state transition tests and deterministic replay checks.

- **Module 5: Durable Execution and Human-in-the-Loop**
  - **Python:** Idempotency, retry-safe side effects, persistence patterns.
  - **AI Tools:** Checkpointers, thread IDs, interrupts/resume flows.
  - **Project:** Approval-gated workflow that pauses for human review and resumes safely.
  - **Practical Test:** Pass pause/resume checkpoint tests and duplicate-side-effect prevention tests.

- **Module 6: Async and Multi-Agent Coordination**
  - **Python:** `asyncio`, concurrency limits, cancellation handling.
  - **AI Tools:** Parallel subgraphs and streamed progress updates.
  - **Project:** Multi-agent analyst that runs concurrent research tasks and merges outputs.
  - **Practical Test:** Pass concurrency/cancellation tests and merged-output quality checks.

### Phase 3: Langfuse Observability, Evals, and Production Delivery
Focus: Tracing, quality measurement, deployment, and operating the website curriculum.

- **Module 7: End-to-End Tracing with Langfuse**
  - **Python:** Instrumentation patterns and metadata propagation.
  - **AI Tools:** Langfuse callback integration for LangChain/LangGraph, trace/session design.
  - **Project:** Instrument prior modules and debug failures from trace timelines, costs, and latencies.
  - **Practical Test:** Pass trace completeness checks (required spans/tags) and error-trace triage exercises.

- **Module 8: Evaluation with Datasets and Experiments**
  - **Python:** Test harnesses, regression testing, score aggregation.
  - **AI Tools:** Langfuse datasets, versioned experiments, quality metrics.
  - **Project:** Build an eval suite that compares model/prompt changes before release.
  - **Practical Test:** Pass regression-threshold gates and experiment comparison assertions.

- **Module 9: Deploy the Learning Product**
  - **Python:** FastAPI, packaging, environment management, CI with `pytest`.
  - **AI Tools:** Production agent serving + observability dashboards.
  - **Project:** Ship a production API and website integration with monitoring and quality gates.
  - **Practical Test:** Pass endpoint contract tests, smoke tests, and deployment-readiness checks.

---

## Technical Stack
- **Curriculum Backend:** Python 3.10+, FastAPI, `pytest`.
- **AI Runtime:** `langchain`, `langgraph`, provider SDKs (`openai`, `anthropic`).
- **Observability/Evals:** `langfuse` (tracing, prompts, experiments).
- **Website:** React/Next.js + MDX for lessons and embedded code labs.
- **Hands-on Runtime:** In-browser Python execution service (containerized sandbox kernel), notebook UI, and secure test runner API.

## Runtime Security Requirements (Hands-on Playground)
- Per-run ephemeral container/kernel with read-only base image and isolated writable workspace.
- Strict resource controls: CPU/memory quotas, execution timeout, process count limit.
- Network policy by default deny-all egress; allowlisted domains only when a lesson explicitly requires external APIs.
- Filesystem and secret isolation: no host mounts, no plaintext provider keys in learner code, short-lived scoped credentials.
- Abuse prevention: rate limits, queued execution, and audit logs for code runs and grading events.

## Freshness and Accuracy Policy
- Every module links to official docs pages for the specific tool features used in that lesson.
- Curriculum review cadence: monthly docs pass, plus patch updates within 7 days of major breaking changes.
- Dependency policy: pin major versions for lesson stability, update examples when new major versions are adopted.
- Owner: Curriculum Maintainer rotates monthly and signs off each docs pass.
- Enforcement: CI check fails if lesson metadata `last_verified_at` is older than 35 days.
- Release checklist: verify LangChain, LangGraph, and Langfuse example snippets against currently pinned versions before publish.

## Learning Outcome
Students finish with practical Python fluency and the ability to build, observe, evaluate, and deploy production-grade AI agents using the current LangChain/LangGraph/Langfuse ecosystem.

## Non-Negotiable UX Requirements
- Learners can complete all coding exercises without leaving the website.
- Every module includes a runnable playground/notebook and at least one practical graded test.
- Feedback loop target: for non-LLM unit tests (<30 assertions), run + results in under 3 seconds at p95.
- For LLM-backed checks, show streaming progress and complete grading in under 20 seconds at p95.
- All exercise state is auto-saved and resumable from the same browser session.
