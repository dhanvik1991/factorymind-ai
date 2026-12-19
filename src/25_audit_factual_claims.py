import json
import re
from pathlib import Path
from collections import Counter

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

patterns = {
    "Probability claims": r"\b(probability|probabilistic|0\.\d+)\b",
    "Imminent failure claims": r"\b(imminent|will fail|about to fail|certain failure)\b",
    "Bearing diagnosis claims": r"\b(bearing fault|bearing failure|bearing seizure)\b",
    "Pressure assumptions": r"\b(pressure|hydraulic pressure)\b",
    "Unsupported certainty": r"\b(definitely|guaranteed|proves the failure)\b",
    "Synthetic-data caveats": r"\b(synthetic|AI4I 2020)\b",
}

counts = Counter()
examples = {}

for index, record in enumerate(records, start=1):
    prompt = record["enhanced_prompt"]
    completion = record["enhanced_completion"]
    combined = prompt + "\n" + completion

    for label, pattern in patterns.items():
        if re.search(pattern, combined, re.IGNORECASE):
            counts[label] += 1
            examples.setdefault(label, [])
            if len(examples[label]) < 3:
                examples[label].append((index, prompt[:180], completion[:350]))

print("=" * 70)
print("FACTUAL CLAIMS AUDIT")
print("=" * 70)
print("Total records:", len(records))

for label, count in counts.most_common():
    print(f"\n{label}: {count} records")
    for row, prompt, completion in examples[label]:
        print(f"\n  Row {row}")
        print("  Prompt:", prompt)
        print("  Completion:", completion)

print("\nREAD-ONLY AUDIT: original dataset unchanged.")
