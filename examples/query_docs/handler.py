from anthropic import Anthropic

client = Anthropic()


def handle(question: str) -> str:
    reply = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=200,
        messages=[{"role": "user", "content": question}],
    )
    return reply.content[0].text
