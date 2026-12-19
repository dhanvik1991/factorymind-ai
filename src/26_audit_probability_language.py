import json
import re
from pathlib import Path

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

patterns = {
    "Explicit probability": r"\b(probability|likelihood|chance)\b",
    "Decimal probability": r"\b0\.\d+\b",
    "Target label": r"\btarget\s*[:=]\s*[01]\b",
    "Imminent failure": r"\b(imminent|about to fail|will fail)\b",
    "Uncertainty caveat": r"\b(does not prove|not definitive|cannot confirm|requires verification)\b",
}

print("=" * 70)
print("COMPLETION-ONLY PROBABILITY AUDIT")
print("=" * 70)
print("Total records:", len(records))

for label, pattern in patterns.items():
    matches = []

    for i, record in enumerate(records, start=1):
        completion = record["enhanced_completion"]

        if re.search(pattern, completion, re.IGNORECASE):
            matches.append((i, completion))

    print(f"\n{label}: {len(matches)} records")

    for row, completion in matches[:4]:
        print(f"\n  Row {row}:")
        print(" ", re.sub(r"\s+", " ", completion)[:550])

print("\nREAD-ONLY AUDIT: original dataset unchanged.")
