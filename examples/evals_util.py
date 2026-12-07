from openai import OpenAI

client = OpenAI()


def grade(answer: str, expected: str) -> bool:
    reply = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": f"Does '{answer}' match '{expected}'? yes or no"}],
    )
    return reply.choices[0].message.content.strip().lower().startswith("yes")
