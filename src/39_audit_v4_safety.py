import json
import re
from pathlib import Path
from collections import Counter

PATH = Path("data/adaption/manufacturing_knowledge_curated_v4.jsonl")

records = [
    json.loads(line)
    for line in PATH.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

patterns = {
    "Emergency stop language": r"\b(immediately engage|immediately press|hit the e-stop|activate the emergency stop)\b",
    "Unconditional shutdown": r"\b(shut down immediately|immediate shutdown is required|must be shut down immediately)\b",
    "Imminent failure claims": r"\b(imminent failure|will fail immediately|failure is imminent|certain to fail)\b",
    "Unsupported probability language": r"\b(85% probability|90% probability|high probability of failure|certain probability)\b",
    "Unsafe fitting or pressure advice": r"\b(loosen|disconnect|remove)\b.{0,90}\b(fitting|pressurized line|pressure line)\b",
    "Manual rotation instructions": r"\b(manually rotate|rotate the shaft by hand|turn the shaft by hand)\b",
    "LOTO references": r"\b(lockout/tagout|LOTO)\b",
    "AI certainty claims": r"\b(AI prediction proves|AI confirms failure|model proves failure)\b",
}

counts = Counter()
examples = {key: [] for key in patterns}

for index, record in enumerate(records, 1):
    text = (
        str(record.get("enhanced_prompt", ""))
        + "\n"
        + str(record.get("enhanced_completion", ""))
    )

    for label, pattern in patterns.items():
        matches = list(re.finditer(pattern, text, re.I))
        if matches:
            counts[label] += len(matches)
            if len(examples[label]) < 5:
                for match in matches[:2]:
                    start = max(0, match.start() - 100)
                    end = min(len(text), match.end() + 160)
                    examples[label].append(
                        (index, text[start:end].replace("\n", " "))
                    )

print("=" * 75)
print("FACTORYMIND V4 — SAFETY LANGUAGE AUDIT")
print("=" * 75)
print("Total records:", len(records))

for label in patterns:
    print(f"\n{label}: {counts[label]}")
    for row, snippet in examples[label]:
        print(f"  Row {row}: {snippet}")

print("\nREAD-ONLY AUDIT COMPLETE.")
print("Keyword matches require manual review; they are not confirmed defects.")
