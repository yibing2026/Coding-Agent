"""Research tool boundary for an OpenHarness-style coding agent."""

from __future__ import annotations

from .models import ResearchRequest, ResearchResult, Source
from .source_verifier import SourceVerifier


class ResearchReportTool:
    """Read-only research tool.

    This class is intentionally framework-neutral. An OpenHarness integration
    can wrap it with BaseTool and expose the same request/result contract.
    """

    name = "research_report"
    description = "Research a technical question using private KB and web sources."

    def __init__(self, verifier: SourceVerifier | None = None) -> None:
        self.verifier = verifier or SourceVerifier()

    def is_read_only(self) -> bool:
        """Research only returns context and must not mutate the workspace."""
        return True

    async def run(self, request: ResearchRequest) -> ResearchResult:
        """Run the research workflow.

        TODO:
        - call GPT Researcher service or subprocess
        - merge private KB and web retriever outputs
        - generate concise coding context
        - run source verification
        """
        sources = [
            Source(
                title="Placeholder source",
                url="kb://placeholder",
                snippet=f"Placeholder research context for: {request.query}",
                source_type="private_kb" if request.use_private_kb else "web",
            )
        ]
        claims = [f"Research context is required for {request.query}"]
        verifications = self.verifier.verify(claims, sources) if request.verify_sources else []
        return ResearchResult(
            answer_summary=f"Research placeholder for: {request.query}",
            implementation_notes=["Connect this tool to GPT Researcher before production use."],
            api_constraints=[],
            sources=sources,
            verifications=verifications,
            recommended_next_actions=["Implement GPT Researcher integration.", "Add eval tasks."],
        )

