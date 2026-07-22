# Copyright (c) 2025 Trae Agent contributors
# SPDX-License-Identifier: MIT

"""Trae Tool adapter for the research-augmented coding workflow."""

from __future__ import annotations

import json

from research_augmented_coding_agent.models import ResearchRequest
from research_augmented_coding_agent.research_tool import (
    ResearchReportTool as ResearchWorkflow,
)
from trae_agent.tools.base import Tool, ToolCallArguments, ToolExecResult, ToolParameter


class ResearchReportTool(Tool):
    """Expose the research workflow through Trae's native Tool contract.

    The tool is read-only: it returns research context and never mutates the
    workspace. This keeps research inside Trae's normal ToolExecutor and
    trajectory-recording path.
    """

    def __init__(self, model_provider: str | None = None):
        super().__init__(model_provider=model_provider)
        self._workflow = ResearchWorkflow()

    def get_name(self) -> str:
        return "research_report"

    def get_description(self) -> str:
        return (
            "Research a technical coding question using source-backed context. "
            "This tool is read-only and must be used before editing unfamiliar APIs."
        )

    def get_parameters(self) -> list[ToolParameter]:
        return [
            ToolParameter(
                name="query",
                type="string",
                description="The technical question that needs source-backed research.",
            ),
            ToolParameter(
                name="domains",
                type="array",
                description="Optional source domains to prioritize.",
                items={"type": "string"},
                required=False,
            ),
            ToolParameter(
                name="use_private_kb",
                type="boolean",
                description="Whether the private knowledge-base retriever may be used.",
                required=False,
            ),
            ToolParameter(
                name="verify_sources",
                type="boolean",
                description="Whether claims should be aligned with retrieved sources.",
                required=False,
            ),
            ToolParameter(
                name="max_sources",
                type="integer",
                description="Maximum number of sources to return.",
                required=False,
            ),
        ]

    async def execute(self, arguments: ToolCallArguments) -> ToolExecResult:
        query = arguments.get("query")
        if not isinstance(query, str) or not query.strip():
            return ToolExecResult(
                error="The 'query' argument must be a non-empty string.",
                error_code=-1,
            )

        domains = arguments.get("domains", [])
        if not isinstance(domains, list) or not all(isinstance(item, str) for item in domains):
            return ToolExecResult(
                error="The 'domains' argument must be an array of strings.",
                error_code=-1,
            )

        request = ResearchRequest(
            query=query.strip(),
            domains=domains,
            use_private_kb=bool(arguments.get("use_private_kb", True)),
            verify_sources=bool(arguments.get("verify_sources", True)),
            max_sources=max(1, min(int(arguments.get("max_sources", 8)), 20)),
        )
        result = await self._workflow.run(request)
        return ToolExecResult(
            output=json.dumps(
                {
                    "answer_summary": result.answer_summary,
                    "implementation_notes": result.implementation_notes,
                    "api_constraints": result.api_constraints,
                    "sources": [source.__dict__ for source in result.sources],
                    "verifications": [item.__dict__ for item in result.verifications],
                    "unsupported_claims": [item.__dict__ for item in result.unsupported_claims],
                    "recommended_next_actions": result.recommended_next_actions,
                },
                ensure_ascii=False,
            )
        )
