"""Shared data models for the research-augmented coding agent."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


SupportLevel = Literal["supported", "weakly_supported", "unsupported"]


@dataclass
class Source:
    """A source document or snippet used by the research workflow."""

    title: str
    url: str
    snippet: str
    source_type: str = "web"


@dataclass
class ClaimVerification:
    """Structured verification result for one generated claim."""

    claim: str
    support_level: SupportLevel
    evidence: str
    source_url: str
    reason: str = ""


@dataclass
class ResearchRequest:
    """Input for the research_report tool."""

    query: str
    domains: list[str] = field(default_factory=list)
    use_private_kb: bool = True
    verify_sources: bool = True
    max_sources: int = 8


@dataclass
class ResearchResult:
    """Output returned to the coding agent."""

    answer_summary: str
    implementation_notes: list[str]
    api_constraints: list[str]
    sources: list[Source]
    verifications: list[ClaimVerification]
    recommended_next_actions: list[str]

    @property
    def unsupported_claims(self) -> list[ClaimVerification]:
        """Return claims that should not be trusted as implementation facts."""
        return [item for item in self.verifications if item.support_level == "unsupported"]

