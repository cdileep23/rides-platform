import os

from anthropic import Anthropic
from openai import OpenAI

openai_client = OpenAI()
anthropic_client = Anthropic(api_key=os.environ["FARE_ANTHROPIC_KEY"])


def explain_fare(low: float, high: float, surge: float) -> str:
    reply = openai_client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Explain a ride fare range in one short sentence."},
            {"role": "user", "content": f"{low}-{high} dollars, surge {surge}"},
        ],
    )
    return reply.choices[0].message.content


def second_opinion(text: str) -> str:
    reply = anthropic_client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=200,
        messages=[{"role": "user", "content": f"Is this fare explanation clear? {text}"}],
    )
    return reply.content[0].text
