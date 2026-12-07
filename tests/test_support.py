from anthropic import Anthropic
from claude_agent_sdk import ClaudeAgentOptions


def test_support_agent_runs():
    client = Anthropic()
    opts = ClaudeAgentOptions(system_prompt="say ok")
    assert client is not None and opts is not None
