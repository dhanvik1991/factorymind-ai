import json
import re
from pathlib import Path

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

probability_terms = re.compile(
    r"\b(probability|probabilistic|likelihood|confidence score|"
    r"failure risk score|risk score|chance)\b",
    re.IGNORECASE,
)

decimal_pattern = re.compile(r"\b0\.\d+\b")

flagged = []

for row, record in enumerate(records, start=1):
    prompt = record["enhanced_prompt"]
    completion = record["enhanced_completion"]

    prompt_numbers = set(decimal_pattern.findall(prompt))

    for sentence in re.split(r"(?<=[.!?])\s+", completion):
        if not probability_terms.search(sentence):
            continue

        numbers = set(decimal_pattern.findall(sentence))
        unsupported = numbers - prompt_numbers

        if unsupported:
            flagged.append(
                (row, sorted(unsupported), sentence.strip())
            )

print("=" * 70)
print("POTENTIALLY UNSUPPORTED PROBABILITY VALUES")
print("=" * 70)
print("Flagged answer sentences:", len(flagged))

for row, numbers, sentence in flagged[:30]:
    print(f"\nRow {row} | Values not found in prompt: {numbers}")
    print(sentence[:650])

print("\nThis is a review list, not a confirmed error list.")
print("READ-ONLY: original dataset unchanged.")
