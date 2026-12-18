
import json
from pathlib import Path
from collections import Counter

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_FILE = (
    PROJECT_ROOT / "data" / "adaption" / "manufacturing_knowledge.jsonl"
)

print("=" * 65)
print("FACTORYMIND AI - MANUFACTURING DATASET INSPECTION")
print("=" * 65)

if not DATASET_FILE.exists():
    raise FileNotFoundError(f"Dataset not found: {DATASET_FILE}")

records = []
invalid_lines = []
key_counts = Counter()

with DATASET_FILE.open("r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        if not line.strip():
            continue

        try:
            record = json.loads(line)
            if not isinstance(record, dict):
                invalid_lines.append(line_number)
                continue

            records.append(record)
            key_counts.update(record.keys())

        except json.JSONDecodeError:
            invalid_lines.append(line_number)

print("\nTotal valid records:", len(records))
print("Invalid JSON lines:", len(invalid_lines))

if invalid_lines:
    print("Invalid line numbers:", invalid_lines[:20])

print("\nFields found:")
for key, count in key_counts.most_common():
    print(f"  {key}: present in {count} records")

print("\nFirst 3 records:")
for index, record in enumerate(records[:3], start=1):
    print(f"\n--- RECORD {index} ---")
    print(json.dumps(record, indent=2, ensure_ascii=False)[:2500])

# Check exact duplicate records
serialized = [
    json.dumps(record, sort_keys=True, ensure_ascii=False)
    for record in records
]

duplicate_count = len(serialized) - len(set(serialized))

print("\nDuplicate records:", duplicate_count)

# Check for empty values
empty_counts = Counter()

for record in records:
    for key, value in record.items():
        if value is None or value == "":
            empty_counts[key] += 1

print("\nEmpty fields:")
if empty_counts:
    for key, count in empty_counts.items():
        print(f"  {key}: {count}")
else:
    print("  No empty fields detected.")

print("\nDataset file size:",
      round(DATASET_FILE.stat().st_size / 1024, 2), "KB")

print("\nINSPECTION COMPLETED")
