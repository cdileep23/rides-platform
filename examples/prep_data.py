import csv

from anthropic import Anthropic

client = Anthropic()

with open("trips.csv") as f:
    rows = list(csv.DictReader(f))
summary = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=200,
    messages=[{"role": "user", "content": f"Summarize {len(rows)} trips"}],
)
print(summary.content[0].text)
