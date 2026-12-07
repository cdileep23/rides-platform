import csv

from openai import OpenAI

client = OpenAI()

with open("trips.csv") as f:
    rows = list(csv.DictReader(f))
summary = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[{"role": "user", "content": f"Summarize {len(rows)} trips"}],
)
print(summary.choices[0].message.content)
