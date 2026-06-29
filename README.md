# Research-Augmented Coding Agent

> A coding-agent modification project based on OpenHarness and GPT Researcher.

This repository documents and implements a research-augmented coding agent: a coding agent that can call a verified research workflow before editing code, especially for new APIs, version migrations, unfamiliar libraries, and business-specific engineering rules.

## Attribution

This is a secondary-development / modification project, not a from-scratch replacement for the upstream frameworks.

- OpenHarness: https://github.com/HKUDS/OpenHarness
- GPT Researcher: https://github.com/assafelovic/gpt-researcher

OpenHarness is used as the coding-agent runtime reference: agent loop, tool registry, permissions, stream events, and traceable tool execution.

GPT Researcher is used as the research workflow reference: query planning, retrieval, scraping, context compression, report generation, and multi-agent fact checking.

My work focuses on integrating these ideas into a business-oriented Research Tool, private knowledge-base retrieval, source verification, trace logging, and evaluation.

## Why This Project

Coding agents often fail on tasks that require fresh or domain-specific knowledge:

- new library APIs
- breaking changes between versions
- configuration details
- undocumented business rules
- error messages that need source-backed diagnosis

The goal is to let a coding agent ask a research agent for verified, source-backed coding context before it edits files or runs tests.

## Architecture

```mermaid
flowchart LR
    U["User coding task"] --> OH["OpenHarness-style Runtime"]
    OH --> QE["Agent Loop"]
    QE --> TR["Tool Registry"]
    TR --> RT["research_report tool"]
    TR --> BT["business tools"]
    RT --> GR["GPT Researcher-style Workflow"]
    GR --> KB["Private Knowledge Base"]
    GR --> WEB["Web Retrievers"]
    GR --> MA["Multi-Agent Research"]
    MA --> SV["Source Verification"]
    SV --> QE
    QE --> CODE["Edit / Test / Trace"]
```

## Planned Core Modules

- `research_report` tool: a read-only tool exposed to the coding agent.
- private knowledge-base retriever: retrieves internal docs, issues, API notes, and business rules.
- source verifier: checks whether research claims are supported by retrieved sources.
- trace logger: records model turns, tool calls, permission decisions, citations, failures, tests, cost, and latency.
- eval harness: compares baseline coding agent vs research-augmented coding agent.

## Repository Structure

```text
.
├── docs/
│   ├── architecture.md
│   ├── source_reading_notes.md
│   └── interview_guide.md
├── examples/
│   └── sample_trace.jsonl
├── src/
│   └── research_augmented_coding_agent/
│       ├── __init__.py
│       ├── models.py
│       ├── research_tool.py
│       ├── source_verifier.py
│       └── trace.py
└── tests/
    └── test_source_verifier.py
```

## Current Status

This repository currently contains:

- architecture design
- source-code reading notes for OpenHarness and GPT Researcher
- interview-ready project explanation
- initial Python skeleton for the Research Tool, source verification, and trace logging

Next implementation steps:

1. Connect `ResearchReportTool` to a local GPT Researcher service or subprocess.
2. Add private knowledge-base ingestion and vector retrieval.
3. Implement structured claim-source verification.
4. Add OpenHarness tool registration patch.
5. Build coding-task evaluation cases.

## Interview Summary

One-liner:

> I modified the OpenHarness-style coding-agent runtime and GPT Researcher-style multi-agent research workflow into a Research-Augmented Coding Agent. The coding agent can call a read-only research tool backed by private knowledge-base retrieval, web research, source verification, trace logging, and evaluation.

Key points:

- I do not claim OpenHarness or GPT Researcher as my original projects.
- My work is in source-code analysis, integration design, business toolchain replacement, private KB retrieval, verification, trace, and eval.
- The engineering value is turning research into a safe, observable, and measurable tool for coding agents.

## License

This repository is for learning and portfolio demonstration. Upstream project licenses should be respected when reusing code from OpenHarness or GPT Researcher.

