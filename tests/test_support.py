from agents import Agent, Runner


def test_support_agent_runs():
    agent = Agent(name="t", instructions="say ok")
    assert Runner.run_sync(agent, "hi") is not None
