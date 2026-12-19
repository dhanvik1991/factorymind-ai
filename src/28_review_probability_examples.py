import json
from pathlib import Path

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

for row in [922, 988]:
    record = records[row - 1]

    print("\n" + "=" * 75)
    print(f"ROW {row}")
    print("=" * 75)

    print("\nPROMPT:\n")
    print(record["enhanced_prompt"])

    print("\nCOMPLETION:\n")
    print(record["enhanced_completion"])

print("\nREAD-ONLY REVIEW. ORIGINAL DATASET UNCHANGED.")
