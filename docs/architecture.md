# Architecture

## Merged Project Boundary

The repository now uses Trae Agent as the coding-agent runtime and the
research-augmented package as a domain-specific tool layer. The personal
integration point is `trae_agent/tools/research_report_tool.py`.

## Design Goal

Build a coding agent that can perform source-backed research before changing code.

The system has two sides:

- Coding execution side: Trae Agent runtime, with OpenHarness concepts kept as
  architectural references.
- Research side: GPT Researcher-style workflow.

## OpenHarness-Side Concepts

Important source concepts from OpenHarness:

- `QueryEngine.submit_message()`: owns conversation state and starts the tool-aware loop.
- `run_query()`: repeatedly calls the model, executes requested tools, and appends tool results.
- `ToolRegistry`: maps tool names to implementations and exposes tool schemas to the model.
- `BaseTool`: defines `name`, `description`, `input_model`, `execute`, and `is_read_only`.
- `PermissionChecker`: blocks sensitive paths, denied tools, denied commands, and mutating tools in plan/default modes.
- stream events: `AssistantTextDelta`, `ToolExecutionStarted`, `ToolExecutionCompleted`, `AssistantTurnComplete`.

Modification strategy:

Do not rewrite the core loop first. Extend the tool registry with business tools and a read-only research tool.

## GPT Researcher-Side Concepts

Important source concepts from GPT Researcher:

- `GPTResearcher`: top-level research agent.
- `ResearchConductor`: planning, retrieval, scraping, and context gathering.
- `ContextManager`: context compression and similarity matching.
- `VectorStoreWrapper`: private knowledge-base vector retrieval.
- `ReportGenerator`: final report writing.
- multi-agent workflow: planner, researcher, writer, fact checker, publisher.

Modification strategy:

Add a private knowledge-base retriever and strengthen fact checking into structured source verification.

## Integration Boundary

The integration boundary is a `research_report` tool:

Input:

- technical question
- optional domains
- whether to use private KB
- whether to verify sources
- max source count

Output:

- concise answer summary
- implementation notes
- API constraints
- citations
- unsupported claims
- recommended next actions

## Evaluation

Baseline:

- OpenHarness-style coding agent without Research Tool.

Treatment:

- OpenHarness-style coding agent with Research Tool enabled.

Metrics:

- task success rate
- tests pass rate
- average turns
- average tool calls
- research tool usage
- citation coverage
- unsupported claims
- latency
- cost
