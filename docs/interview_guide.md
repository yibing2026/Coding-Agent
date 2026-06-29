# Interview Guide

## 30-Second Pitch

I built a Research-Augmented Coding Agent based on OpenHarness and GPT Researcher. OpenHarness provides the coding-agent runtime: tool loop, registry, permissions, and traceable execution. GPT Researcher provides the research workflow: query planning, retrieval, context compression, report generation, and fact checking. My work is integrating them through a read-only `research_report` tool, adding private knowledge-base retrieval, source verification, trace logging, and evaluation.

## How To Explain Attribution

I would say:

> This is a secondary-development project based on OpenHarness and GPT Researcher. I do not claim the upstream frameworks as original work. My contribution is reading and modifying the architecture: replacing the toolchain with business tools, wrapping research as a safe tool, adding private knowledge-base retrieval, source verification, trace, and evaluation.

## Common Questions

### Why mention the upstream projects?

Because hiding them is a risk. Mentioning them shows source-code reading ability, engineering honesty, and practical modification experience.

### Why not write everything from scratch?

For an Agent development internship, mature open-source frameworks are closer to production constraints. OpenHarness already has tool permissions, stream events, plugins, memory, and runtime assembly. GPT Researcher already has research planning and retrieval workflows. The valuable work is adapting them safely and measurably.

### What exactly did you modify?

The target modification is:

- add `research_report` tool to the OpenHarness-style tool registry
- replace/extend default tools with business tools
- add private KB retrieval to GPT Researcher-style research
- strengthen fact checking into source verification
- add trace logging and evaluation

### How do you prove it works?

Compare two settings on the same coding tasks:

- baseline: coding agent without Research Tool
- treatment: coding agent with Research Tool

Measure test pass rate, task success rate, tool calls, latency, cost, citation coverage, and unsupported claims.

