import json
import re
from pathlib import Path

PATH = Path("data/adaption/manufacturing_knowledge_curated_v4.jsonl")

records = [
    json.loads(line)
    for line in PATH.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

pattern = re.compile(
    r"\b(shut down immediately|immediate shutdown is required|"
    r"must be shut down immediately|shutdown immediately)\b",
    re.I,
)

print("FACTORYMIND V4 — SHUTDOWN LANGUAGE REVIEW")
print("=" * 75)

count = 0

for row, record in enumerate(records, 1):
    for field in ("enhanced_prompt", "enhanced_completion"):
        text = record.get(field, "")
        for match in pattern.finditer(text):
            count += 1
            start = max(0, match.start() - 350)
            end = min(len(text), match.end() + 450)

            print(f"\nROW {row} | {field}")
            print("-" * 75)
            print(text[start:end].replace("\n", " "))

print("\nTotal matching passages:", count)
print("READ-ONLY REVIEW COMPLETE.")
