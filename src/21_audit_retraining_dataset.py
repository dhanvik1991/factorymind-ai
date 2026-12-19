import json
import re
from pathlib import Path
from collections import Counter
from statistics import mean

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

categories = {
    "bearing and lubrication": ["bearing", "lubrication", "seizure"],
    "temperature and thermal": ["temperature", "thermal", "overheating"],
    "torque and rotational speed": ["torque", "rotational speed", "rpm"],
    "tool wear": ["tool wear", "cutting tool", "wear"],
    "AI and predictive maintenance": ["AI4I", "predictive", "failure probability"],
    "safety and maintenance": ["lockout", "tagout", "isolation", "maintenance"],
    "sensors and diagnostics": ["sensor", "vibration", "telemetry"],
}

lengths = []
category_counts = Counter()
suspicious = []

for i, row in enumerate(records, 1):
    prompt = row.get("enhanced_prompt") or ""
    completion = row.get("enhanced_completion") or ""
    combined = (prompt + " " + completion).lower()

    lengths.append((len(prompt), len(completion)))

    for category, terms in categories.items():
        if any(term.lower() in combined for term in terms):
            category_counts[category] += 1

    cues = [
        term for term in
        ["coral bleaching", "marine ecosystem", "bleaching event",
         "unrelated analogy", "probability of 0.85"]
        if term in combined
    ]

    if cues:
        suspicious.append((i, cues, prompt[:220].replace("\n", " ")))

print("=" * 65)
print("FACTORYMIND AI - RETRAINING DATASET AUDIT")
print("=" * 65)
print("Total records:", len(records))
print("Average prompt characters:", round(mean(x[0] for x in lengths)))
print("Average completion characters:", round(mean(x[1] for x in lengths)))

print("\nTOPIC COVERAGE")
for category, count in category_counts.most_common():
    print(f"{category}: {count}/{len(records)}")

print("\nSUSPICIOUS CONTEXTS")
print("Count:", len(suspicious))
for row, cues, prompt in suspicious[:30]:
    print(f"\nRow {row} | {', '.join(cues)}")
    print(prompt)

print("\nAUDIT COMPLETE - ORIGINAL DATASET NOT MODIFIED")
