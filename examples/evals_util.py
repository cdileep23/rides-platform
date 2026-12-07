from anthropic import Anthropic

client = Anthropic()


def grade(answer: str, expected: str) -> bool:
    reply = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=32,
        messages=[{"role": "user", "content": f"Does '{answer}' match '{expected}'? yes or no"}],
    )
    return reply.content[0].text.strip().lower().startswith("yes")
