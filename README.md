# Research-Augmented Trae Agent

> A source-backed coding agent built by integrating Trae Agent with a research-augmented tool layer.

This repository contains a real Trae Agent runtime and a `research_report` tool adapter. The runtime handles LLM calls, tool schemas, tool execution, MCP/Docker integration, trajectory recording, and SWE-bench-style evaluation. The research layer provides a structured contract for technical research, source verification, private knowledge-base retrieval, and coding-task evaluation.

## Project Positioning

This is a secondary-development project. Trae Agent remains the engineering runtime foundation, while the personal contribution is the research-augmented layer and its reliability/evaluation design.

```mermaid
flowchart TD
    U["User coding task"] --> R["Trae Agent Runtime"]
    R --> L["LLM Client"]
    R --> T["Tool Registry / Executor"]
    T --> F["File / Bash / Test Tools"]
    T --> Q["research_report"]
    Q --> P["ResearchRequest"]
    P --> K["Private KB / Web Retriever"]
    K --> V["Source Verifier"]
    V --> C["ResearchResult with citations"]
    C --> R
    R --> H["Trajectory / Patch / Evaluation"]
```

## What Was Integrated

- Trae Agent runtime under `trae_agent/`
- Trae `Tool`, `ToolCall`, `ToolResult`, `ToolExecutor`, and JSON Schema generation
- Sequential and parallel tool execution
- Multiple LLM adapters, CLI, MCP, Docker, and trajectory recording
- Trae evaluation entry points under `evaluation/`
- `ResearchReportTool` as a native Trae `Tool`
- Existing research data models and source-verification interface under `src/`

The adapter is registered in `trae_agent/tools/__init__.py` and added to the default software-engineering tool set. It is read-only and returns structured JSON to the normal Trae tool loop.

## Runtime Flow

```text
User task
  -> TraeAgent.new_task()
  -> BaseAgent.execute_task()
  -> LLMClient.chat(messages, tools)
  -> model tool call
  -> schema validation and ToolExecutor
  -> research_report / edit / bash / test
  -> ToolResult and optional reflection
  -> next model turn
  -> task_done or max_steps
  -> trajectory and patch output
```

Read-only research and repository inspection can be executed in parallel when independent. Code edits and tests remain sequential because they depend on the latest workspace state.

## Research Tool Contract

Input:

```json
{
  "query": "Redis Python client v4 to v5 migration",
  "domains": ["redis.io", "github.com"],
  "use_private_kb": true,
  "verify_sources": true,
  "max_sources": 8
}
```

Output:

```json
{
  "answer_summary": "...",
  "implementation_notes": [],
  "api_constraints": [],
  "sources": [],
  "verifications": [],
  "unsupported_claims": [],
  "recommended_next_actions": []
}
```

The current research workflow returns a deterministic placeholder source so the integration and tool loop can be tested without network access. The next implementation step is to connect the workflow to a local GPT Researcher service or a private knowledge-base retriever.

## Quick Start

Requires Python 3.12+ and `uv`.

```bash
uv sync --extra dev
copy trae_config.yaml.example trae_config.yaml
```

Set a provider API key in `trae_config.yaml` or the corresponding environment variable, then run:

```bash
uv run trae-cli run "Inspect the repository and explain how to migrate the HTTP client" \
  --working-dir "C:\\path\\to\\repo" \
  --config-file trae_config.yaml \
  --trajectory-file traces/demo.json
```

To enable the research tool explicitly, include `research_report` in the `agents.trae_agent.tools` list in the YAML configuration.

## Testing

```bash
uv run pytest
```

The research-layer unit tests can also be run without an LLM provider:

```bash
uv run pytest tests/test_source_verifier.py tests/test_research_report_tool.py
```

## Evaluation Plan

The intended experiment compares:

- **Baseline:** Trae Agent without `research_report`
- **Treatment:** Trae Agent with `research_report` and source verification

Metrics include task success, test pass rate, patch success, citation coverage, unsupported-claim rate, tool calls, latency, token cost, and cache hit rate. SWE-bench evaluation requires Docker and the benchmark harness; no benchmark result is claimed until an experiment is actually run.

## Attribution and License

This repository incorporates Trae Agent source code. See `LICENSE-TRAE.md` for the upstream MIT license and attribution. The research-augmented layer is the code under `src/research_augmented_coding_agent/` and the adapter under `trae_agent/tools/research_report_tool.py`.

Upstream references:

- Trae Agent: https://github.com/bytedance/trae-agent
- OpenHarness: https://github.com/HKUDS/OpenHarness
- GPT Researcher: https://github.com/assafelovic/gpt-researcher
