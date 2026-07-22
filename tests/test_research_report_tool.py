import asyncio
import json

from trae_agent.tools.base import ToolCallArguments
from trae_agent.tools.research_report_tool import ResearchReportTool


def test_research_report_tool_exposes_native_schema():
    tool = ResearchReportTool()

    assert tool.get_name() == "research_report"
    schema = tool.get_input_schema()
    assert schema["properties"]["query"]["type"] == "string"
    assert schema["properties"]["domains"]["type"] == "array"


def test_research_report_tool_returns_structured_result():
    tool = ResearchReportTool()
    result = asyncio.run(
        tool.execute(
            ToolCallArguments(
                {
                    "query": "How should an unfamiliar API be migrated?",
                    "domains": ["example.com"],
                    "max_sources": 2,
                }
            )
        )
    )

    assert result.error_code == 0
    payload = json.loads(result.output or "{}")
    assert payload["answer_summary"]
    assert payload["sources"]
    assert "verifications" in payload


def test_research_report_tool_rejects_empty_query():
    tool = ResearchReportTool()
    result = asyncio.run(tool.execute(ToolCallArguments({"query": ""})))

    assert result.error_code != 0
    assert "query" in (result.error or "")
