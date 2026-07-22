# Copyright (c) 2026
# SPDX-License-Identifier: MIT

"""Failure classification and advisory recovery strategies for code agents."""

from dataclasses import dataclass
from enum import Enum

from trae_agent.tools.base import ToolResult


class FailureType(str, Enum):
    """Coarse failure classes used to select a recovery strategy."""

    PATH_ERROR = "path_error"
    COMMAND_ERROR = "command_error"
    TIMEOUT_ERROR = "timeout_error"
    TEST_FAILURE = "test_failure"
    EDIT_FAILURE = "edit_failure"
    UNKNOWN_FAILURE = "unknown_failure"


@dataclass(frozen=True)
class RecoveryDecision:
    """One policy decision generated from a failed tool result."""

    failure_type: FailureType
    tool_name: str
    strategy: str
    hint: str
    retry_count: int

    def as_dict(self) -> dict[str, object]:
        """Return a JSON-compatible representation for trajectory recording."""
        return {
            "failure_type": self.failure_type.value,
            "tool_name": self.tool_name,
            "strategy": self.strategy,
            "retry_count": self.retry_count,
            "hint": self.hint,
        }


class RecoveryPolicy:
    """Map tool failures to lightweight, model-visible recovery advice.

    The policy is deliberately advisory: it does not retry or mutate tool arguments
    itself, so the LLM keeps control of the next action and unknown failures remain
    recoverable through the generic fallback hint.
    """

    _strategies: dict[FailureType, tuple[str, str]] = {
        FailureType.PATH_ERROR: (
            "verify_path_before_edit",
            "Inspect the repository tree and search for the correct path before editing or reading again.",
        ),
        FailureType.COMMAND_ERROR: (
            "diagnose_command_environment",
            "Check the working directory, command availability, and dependency environment; simplify the command before retrying.",
        ),
        FailureType.TIMEOUT_ERROR: (
            "narrow_command_scope",
            "Reduce the command scope, avoid an unbounded process, and retry with a shorter, focused check.",
        ),
        FailureType.TEST_FAILURE: (
            "localize_failing_test",
            "Read the traceback and isolate the smallest failing test or assertion before changing the implementation.",
        ),
        FailureType.EDIT_FAILURE: (
            "refresh_edit_context",
            "Re-read the target file and confirm the exact surrounding text before attempting the edit again.",
        ),
        FailureType.UNKNOWN_FAILURE: (
            "reconsider_next_action",
            "Summarize the failure, inspect the available evidence, and choose a different minimal next action instead of repeating blindly.",
        ),
    }

    def classify(self, tool_result: ToolResult) -> FailureType | None:
        """Classify a failed result using stable error-message cues."""
        if tool_result.success:
            return None

        error = (tool_result.error or tool_result.result or "").lower()
        if any(token in error for token in ("timed out", "timeout", "deadline exceeded")):
            return FailureType.TIMEOUT_ERROR
        if any(
            token in error
            for token in (
                "no such file",
                "file not found",
                "path not found",
                "parent path not found",
                "does not exist",
                "invalid path",
                "cannot find the path",
            )
        ):
            return FailureType.PATH_ERROR
        if any(
            token in error
            for token in (
                "pytest",
                "unittest",
                "go test",
                "npm test",
                "cargo test",
                "jest",
                "assertionerror",
                "test failed",
                "failed tests",
            )
        ) or "assertion" in error:
            return FailureType.TEST_FAILURE
        if any(
            token in error
            for token in (
                "no matches",
                "multiple occurrences",
                "old_str",
                "file_text is required",
                "insert_line",
                "unrecognized command",
                "edit failed",
            )
        ):
            return FailureType.EDIT_FAILURE
        if any(
            token in error
            for token in (
                "command not found",
                "not recognized",
                "returncode",
                "exit code",
                "error running bash",
                "error starting bash",
            )
        ):
            return FailureType.COMMAND_ERROR
        return FailureType.UNKNOWN_FAILURE

    def decide(
        self, tool_result: ToolResult, previous_decisions: list[RecoveryDecision] | None = None
    ) -> RecoveryDecision | None:
        """Create a recovery decision and account for repeated failures in the trajectory."""
        failure_type = self.classify(tool_result)
        if failure_type is None:
            return None

        previous = previous_decisions or []
        retry_count = sum(
            decision.tool_name == tool_result.name and decision.failure_type == failure_type
            for decision in previous
        )
        strategy, action = self._strategies[failure_type]
        attempt = retry_count + 1
        hint = (
            f"[Adaptive recovery | {failure_type.value} | {tool_result.name}]\n"
            f"This is recovery attempt {attempt}. {action}"
        )
        if retry_count:
            hint += " Do not repeat the same tool call without adding new evidence."

        return RecoveryDecision(
            failure_type=failure_type,
            tool_name=tool_result.name,
            strategy=strategy,
            hint=hint,
            retry_count=retry_count,
        )
