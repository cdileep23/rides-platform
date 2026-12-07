from anthropic import Anthropic
from langgraph.prebuilt import create_react_agent


def test_dispatch_agent_builds():
    client = Anthropic()
    agent = create_react_agent(client, tools=[])
    assert agent is not None
