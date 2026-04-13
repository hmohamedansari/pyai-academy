# PyAI Academy Implementation Backlog

Source of truth: [`project_plan.md`](./project_plan.md)  
Last updated: April 13, 2026

## Delivery Rules
- Prioritize browser-first experience: no required local terminal for learners.
- Every curriculum module must ship with at least one practical graded test.
- Freshness policy is enforced in CI (`last_verified_at <= 35 days`).

## Definition of Done (Global)
- Story-level acceptance criteria pass in CI.
- Security controls are enabled for any code-execution path.
- Product behavior is observable in Langfuse for user-facing learning flows.
- Documentation exists for authoring, operating, and troubleshooting.

## Epic E0: Platform Foundation and Security

### Story E0-S1: Runtime Sandbox Service
Implement isolated per-run Python execution for lesson playgrounds.

Acceptance criteria:
- Each execution starts in an ephemeral container/kernel with isolated workspace.
- Execution limits are enforced: CPU, memory, timeout, process count.
- Host filesystem is not mounted into learner runtime.

### Story E0-S2: Network and Secret Controls
Implement deny-by-default egress and secure provider-key handling.

Acceptance criteria:
- Outbound network is blocked by default.
- Lesson-specific allowlist config enables only approved domains.
- Learner code cannot access raw provider secrets.

### Story E0-S3: Test Runner API
Implement secure practical-test execution API.

Acceptance criteria:
- API supports visible tests + hidden tests.
- Test runs are rate-limited and audited.
- API returns structured result payloads for UI rendering.

## Epic E1: Website Learning Experience

### Story E1-S1: Lesson Player
Build lesson page with theory + embedded playground/notebook.

Acceptance criteria:
- Lesson markdown/MDX renders with runnable code blocks.
- Learner can edit and run code without leaving the page.
- Run output and errors render inline.

### Story E1-S2: Autosave and Resume
Implement autosave and restore for learner work.

Acceptance criteria:
- Edits autosave within 2 seconds of inactivity.
- Reload restores latest saved state.
- Resume works across sessions for authenticated users.

### Story E1-S3: Progress and Milestones
Track module completion and capstone progression.

Acceptance criteria:
- Completion events are recorded per lesson and module.
- Dashboard shows progress by phase/module.
- Capstone milestones unlock in order.

## Epic E2: Grading and Feedback Loop

### Story E2-S1: One-Click Practical Tests
Add test execution controls to lesson UI.

Acceptance criteria:
- A learner can run practical tests with one click.
- Test result panel shows pass/fail, failed assertions, and hints.
- Non-LLM tests complete in under 3 seconds at p95.

### Story E2-S2: LLM-Backed Checks
Support rubric-style checks for AI behavior.

Acceptance criteria:
- LLM-backed checks stream progress state in UI.
- End-to-end grading completes in under 20 seconds at p95.
- Rubric score and rationale are persisted.

### Story E2-S3: Retake and Improvement UX
Enable retry loops with guidance.

Acceptance criteria:
- Learner can rerun failed cases without page reload.
- Hints improve with attempt count.
- Attempt history is visible per exercise.

## Epic E3: Curriculum Authoring System

### Story E3-S1: Lesson Schema
Define canonical lesson metadata and content schema.

Acceptance criteria:
- Schema includes `last_verified_at`, module id, dependencies, and grading config.
- Invalid lesson files fail validation in CI.
- Schema docs exist for content authors.

### Story E3-S2: Authoring Tooling
Provide tooling for creating/updating lessons safely.

Acceptance criteria:
- CLI/script generates lesson scaffold with required fields.
- Pre-commit or CI validates metadata and link integrity.
- Author workflow documented with examples.

### Story E3-S3: Practical Test Authoring
Enable author-defined visible and hidden tests per lesson.

Acceptance criteria:
- Authors can define test files and expected output rules.
- Hidden tests are never exposed to client payloads.
- Author preview mode runs tests locally in staging runtime.

## Epic E4: Phase 1 Curriculum Delivery (Modules 1-3)

### Story E4-S1: Module 1 Implementation
Ship "Python Basics Through Prompting" lesson set.

Acceptance criteria:
- Includes web tutor project in built-in playground.
- Practical tests cover input validation, guardrails, output format.
- Lesson completion and scores report to progress dashboard.

### Story E4-S2: Module 2 Implementation
Ship "Typed Python for AI Apps" lesson set.

Acceptance criteria:
- Includes `pydantic` validation project and error handling exercises.
- Practical tests cover schema failures and retry behavior.
- Example solutions pass all visible/hidden tests.

### Story E4-S3: Module 3 Implementation
Ship "LangChain v1 Agent Patterns" lesson set.

Acceptance criteria:
- Includes `create_agent` + middleware + tool failure handling exercises.
- Practical tests cover tool selection and fallback logic.
- Langfuse traces are available for module runs.

## Epic E5: Phase 2 Curriculum Delivery (Modules 4-6)

### Story E5-S1: Module 4 Implementation
Ship "Graph-Based Agent Design" lesson set.

Acceptance criteria:
- Includes LangGraph state modeling exercises.
- Practical tests validate state transitions and replay determinism.
- Learner outputs are inspectable as graph steps.

### Story E5-S2: Module 5 Implementation
Ship "Durable Execution and Human-in-the-Loop" lesson set.

Acceptance criteria:
- Includes pause/resume flows and checkpointer usage.
- Practical tests validate idempotency and duplicate-side-effect prevention.
- Review gates work in browser flow.

### Story E5-S3: Module 6 Implementation
Ship "Async and Multi-Agent Coordination" lesson set.

Acceptance criteria:
- Includes concurrent execution and cancellation exercises.
- Practical tests validate concurrency limits and merged outputs.
- Runtime remains stable under configured parallel load.

## Epic E6: Phase 3 Curriculum Delivery (Modules 7-9)

### Story E6-S1: Module 7 Implementation
Ship "End-to-End Tracing with Langfuse" lesson set.

Acceptance criteria:
- Includes Langfuse callback integration exercises.
- Practical tests validate required spans/tags and trace completeness.
- Learners can inspect trace timeline in lesson UI.

### Story E6-S2: Module 8 Implementation
Ship "Evaluation with Datasets and Experiments" lesson set.

Acceptance criteria:
- Includes dataset creation and experiment comparison exercises.
- Practical tests enforce regression thresholds.
- Experiment results are stored and versioned.

### Story E6-S3: Module 9 Implementation
Ship "Deploy the Learning Product" lesson set.

Acceptance criteria:
- Includes FastAPI deploy and CI pipeline exercises.
- Practical tests validate endpoint contracts and smoke checks.
- Deployment-readiness checklist is part of grading.

## Epic E7: Observability, Analytics, and Operations

### Story E7-S1: Product Telemetry
Instrument core learner and grading flows.

Acceptance criteria:
- Key events are emitted for run, test, pass, fail, and hint usage.
- Dashboards exist for completion, failure hotspots, and latency.
- Alerting is configured for grading/runtime error-rate spikes.

### Story E7-S2: Langfuse Operational Dashboard
Provide operational views for traces, costs, and latency.

Acceptance criteria:
- Team can filter traces by module and lesson.
- Cost and latency are reported by module.
- On-call runbook links from dashboard.

## Epic E8: Freshness and Content Governance

### Story E8-S1: Freshness CI Gate
Implement docs freshness enforcement.

Acceptance criteria:
- CI fails when `last_verified_at` exceeds 35 days.
- Failure output lists stale lessons.
- Override process requires maintainer approval.

### Story E8-S2: Monthly Verification Workflow
Operationalize recurring docs verification.

Acceptance criteria:
- Rotating owner is assigned each month.
- Checklist includes LangChain, LangGraph, and Langfuse snippet validation.
- Verification report is committed with date and owner.

## Suggested Delivery Sequence
1. E0 -> E1 -> E2 (platform, UX, grading primitives).
2. E3 in parallel with E4 (authoring + first curriculum phase).
3. E5 then E6 (advanced curriculum phases).
4. E7 and E8 harden observability and governance before broad release.
