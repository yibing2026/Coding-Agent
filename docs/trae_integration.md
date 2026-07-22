# Trae Agent Integration

## Boundary

Trae Agent is the execution runtime. The research-augmented layer is exposed through a native Trae `Tool` named `research_report`.

```text
TraeAgent
  -> BaseAgent.execute_task
  -> LLMClient.chat
  -> ToolExecutor
  -> ResearchReportTool
  -> research_augmented_coding_agent.ResearchReportTool
  -> ResearchResult
  -> ToolResult back to the next model turn
```

## Adapter Contract

`trae_agent/tools/research_report_tool.py` implements:

- `get_name()` and `get_description()`
- `get_parameters()` for JSON Schema generation
- `execute()` for argument validation and structured output

The adapter does not mutate the workspace. It converts Trae's `ToolCallArguments` into `ResearchRequest`, invokes the research workflow, and serializes `ResearchResult` into a JSON tool result.

## Why the Adapter Is Important

The integration keeps one Agent Loop and one execution path. Research calls therefore receive the same trajectory recording, tool error handling, parallel/sequential execution policy, MCP/Docker boundaries, and max-step control as the built-in coding tools.

## Current Limitations

- The research workflow currently returns a deterministic placeholder source.
- Private knowledge-base ingestion and real web retrieval are not included yet.
- Source verification is a conservative lexical-overlap prototype.
- SWE-bench baseline/treatment numbers are not claimed until an experiment is run.

## Next Steps

1. Replace the placeholder workflow with a local retriever or GPT Researcher service.
2. Add source-version filtering and structured claim extraction.
3. Record citation and cache metadata in `TrajectoryRecorder`.
4. Run a small baseline/treatment benchmark before using performance numbers in a resume.
