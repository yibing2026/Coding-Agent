from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from trae_agent.agent.agent_basics import AgentStep, AgentStepState
from trae_agent.agent.base_agent import BaseAgent
from trae_agent.agent.recovery_policy import FailureType, RecoveryPolicy
from trae_agent.tools.base import ToolCall, ToolResult


def result(error: str, name: str = "bash") -> ToolResult:
    return ToolResult(call_id="call-1", name=name, success=False, error=error)


def test_classify_common_code_agent_failures() -> None:
    policy = RecoveryPolicy()

    assert policy.classify(result("No such file or directory")) == FailureType.PATH_ERROR
    assert policy.classify(result("command not found")) == FailureType.COMMAND_ERROR
    assert policy.classify(result("process timed out")) == FailureType.TIMEOUT_ERROR
    assert policy.classify(result("pytest: test failed with AssertionError")) == FailureType.TEST_FAILURE
    assert policy.classify(result("No matches found for old_str", "str_replace_based_edit_tool")) == FailureType.EDIT_FAILURE
    assert policy.classify(result("service returned an unexpected response")) == FailureType.UNKNOWN_FAILURE
    assert policy.classify(ToolResult(call_id="call-2", name="bash", success=True)) is None


def test_decision_tracks_repeated_failures() -> None:
    policy = RecoveryPolicy()
    first = policy.decide(result("No such file or directory"))
    second = policy.decide(result("No such file or directory"), [first] if first else [])

    assert first is not None
    assert first.retry_count == 0
    assert second is not None
    assert second.retry_count == 1
    assert "Do not repeat" in second.hint
    assert second.as_dict()["failure_type"] == FailureType.PATH_ERROR.value


class StubAgent(BaseAgent):
    def new_task(self, task: str, extra_args=None, tool_names=None) -> None:
        self._task = task

    async def cleanup_mcp_clients(self) -> None:
        return None


@pytest.mark.asyncio
async def test_base_agent_injects_recovery_hint_and_records_metadata() -> None:
    model_config = SimpleNamespace(
        model_provider=SimpleNamespace(provider="anthropic"),
        parallel_tool_calls=False,
        model="test-model",
    )
    agent_config = SimpleNamespace(model=model_config, max_steps=3, tools=[])
    failed = result("No such file or directory")

    with patch("trae_agent.agent.base_agent.LLMClient") as llm_client:
        llm_client.return_value = MagicMock()
        agent = StubAgent(agent_config)
    agent._tool_caller.sequential_tool_call = AsyncMock(return_value=[failed])

    step = AgentStep(step_number=1, state=AgentStepState.THINKING)
    messages = await agent._tool_call_handler(
        [ToolCall(name="bash", call_id="call-1", arguments={})], step
    )

    assert step.extra is not None
    assert step.extra["recovery"][0]["failure_type"] == FailureType.PATH_ERROR.value
    assert step.reflection is not None
    assert "verify_path_before_edit" not in step.reflection
    assert any(message.role == "assistant" and "path_error" in (message.content or "") for message in messages)
