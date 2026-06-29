"""Research-Augmented Coding Agent skeleton."""

from .models import ClaimVerification, ResearchRequest, ResearchResult, Source
from .research_tool import ResearchReportTool
from .source_verifier import SourceVerifier
from .trace import JsonlTraceLogger

__all__ = [
    "ClaimVerification",
    "JsonlTraceLogger",
    "ResearchReportTool",
    "ResearchRequest",
    "ResearchResult",
    "Source",
    "SourceVerifier",
]

