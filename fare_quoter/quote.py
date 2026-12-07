import os

from anthropic import Anthropic

default_client = Anthropic()
named_client = Anthropic(api_key=os.environ["FARE_ANTHROPIC_KEY"])


def explain_fare(low: float, high: float, surge: float) -> str:
    reply = default_client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        system="Explain a ride fare range in one short sentence.",
        messages=[{"role": "user", "content": f"{low}-{high} dollars, surge {surge}"}],
    )
    return reply.content[0].text


def second_opinion(text: str) -> str:
    reply = named_client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=200,
        messages=[{"role": "user", "content": f"Is this fare explanation clear? {text}"}],
    )
    return reply.content[0].text
