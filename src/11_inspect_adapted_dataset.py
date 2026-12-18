
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent

FILE = (
    PROJECT_ROOT
    / "data"
    / "adaption"
    / "manufacturing_knowledge_adapted.jsonl"
)

print("=" * 65)
print("FACTORYMIND AI - ADAPTED DATASET INSPECTION")
print("=" * 65)

if not FILE.exists():
    raise FileNotFoundError(FILE)

records = []
invalid = 0

with FILE.open("r", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue

        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            invalid += 1

print("\nTotal records:", len(records))
print("Invalid JSON lines:", invalid)

keys = Counter()
empty = Counter()

for record in records:
    if isinstance(record, dict):
        keys.update(record.keys())

        for key, value in record.items():
            if value is None or value == "":
                empty[key] += 1

print("\nFields found:")
for key, count in keys.items():
    print(f"  {key}: {count}/{len(records)}")

print("\nEmpty fields:")
if empty:
    for key, count in empty.items():
        print(f"  {key}: {count}")
else:
    print("  None detected")

serialized = [
    json.dumps(r, sort_keys=True, ensure_ascii=False)
    for r in records
]

print("\nExact duplicate records:", len(records) - len(set(serialized)))

print("\nFirst 3 adapted records:")
for i, record in enumerate(records[:3], 1):
    print(f"\n--- RECORD {i} ---")
    print(json.dumps(record, indent=2, ensure_ascii=False)[:3000])

print("\nFile size:", round(FILE.stat().st_size / 1024, 2), "KB")
print("\nINSPECTION COMPLETED")
