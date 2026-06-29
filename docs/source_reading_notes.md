# Source Reading Notes

## OpenHarness

Key files:

- `src/openharness/ui/runtime.py`
- `src/openharness/engine/query_engine.py`
- `src/openharness/engine/query.py`
- `src/openharness/tools/base.py`
- `src/openharness/tools/__init__.py`
- `src/openharness/permissions/checker.py`

Core flow:

1. Runtime builds API client, tool registry, permission checker, hooks, and QueryEngine.
2. QueryEngine appends user message and builds QueryContext.
3. `run_query()` streams model output.
4. If the model returns tool calls, OpenHarness validates, checks permission, executes tools, and appends tool results.
5. The loop continues until no tool call is returned.

Modification point:

Add new tools in the registry layer instead of rewriting the core loop.

## GPT Researcher

Key files:

- `gpt_researcher/agent.py`
- `gpt_researcher/skills/researcher.py`
- `gpt_researcher/skills/context_manager.py`
- `gpt_researcher/context/compression.py`
- `gpt_researcher/vector_store/vector_store.py`
- `gpt_researcher/skills/writer.py`
- `multi_agents/agents/orchestrator.py`
- `multi_agents/agents/fact_checker.py`

Core flow:

1. GPTResearcher initializes research conductor, report generator, context manager, scraper, and curator.
2. ResearchConductor plans research queries and chooses source flow.
3. Retrievers fetch source candidates.
4. Scraper and context compressor produce relevant context.
5. ReportGenerator writes the report.
6. Multi-agent flow can add planner, researcher, writer, and fact checker roles.

Modification point:

Add private KB retrieval and structured claim-source verification.

