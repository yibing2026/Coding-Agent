"""Source verification utilities."""

from __future__ import annotations

from .models import ClaimVerification, Source


class SourceVerifier:
    """Simple deterministic verifier placeholder.

    The production version should extract claims with an LLM and align each
    claim to retrieved source snippets. This placeholder keeps the interface
    testable while the GPT Researcher integration is being built.
    """

    def verify(self, claims: list[str], sources: list[Source]) -> list[ClaimVerification]:
        """Verify claims against source snippets with a conservative heuristic."""
        results: list[ClaimVerification] = []
        for claim in claims:
            matched = self._find_source(claim, sources)
            if matched is None:
                results.append(
                    ClaimVerification(
                        claim=claim,
                        support_level="unsupported",
                        evidence="",
                        source_url="",
                        reason="No source snippet overlapped with the claim.",
                    )
                )
                continue
            results.append(
                ClaimVerification(
                    claim=claim,
                    support_level="weakly_supported",
                    evidence=matched.snippet,
                    source_url=matched.url,
                    reason="Heuristic lexical overlap found. LLM alignment should replace this.",
                )
            )
        return results

    def _find_source(self, claim: str, sources: list[Source]) -> Source | None:
        claim_terms = {term.lower() for term in claim.split() if len(term) > 4}
        if not claim_terms:
            return None
        for source in sources:
            snippet = source.snippet.lower()
            if any(term in snippet for term in claim_terms):
                return source
        return None

