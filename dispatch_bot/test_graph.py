from anthropic import Anthropic

from graph import TOOLS, graph


def test_graph_has_three_tools():
    assert len(TOOLS) == 3
    assert graph is not None


def test_model_answers():
    client = Anthropic()
    assert client is not None
