from research_augmented_coding_agent.models import Source
from research_augmented_coding_agent.source_verifier import SourceVerifier


def test_source_verifier_marks_unmatched_claim_unsupported():
    verifier = SourceVerifier()
    results = verifier.verify(["This claim has no evidence"], [])

    assert results[0].support_level == "unsupported"


def test_source_verifier_finds_weak_overlap():
    verifier = SourceVerifier()
    sources = [
        Source(
            title="API docs",
            url="https://example.com/docs",
            snippet="The migration guide explains the updated configuration format.",
        )
    ]

    results = verifier.verify(["The configuration format was updated"], sources)

    assert results[0].support_level == "weakly_supported"
    assert results[0].source_url == "https://example.com/docs"

