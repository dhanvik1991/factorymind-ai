import csv
from pathlib import Path
from adaption import Adaption

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "data/adaption/manufacturing_knowledge_adapted_check.csv"

DATASET_ID = "3f94406f-7b0c-4dff-b04a-301d06f42876"

print("=" * 65)
print("FACTORYMIND AI - CSV EXPORT DIAGNOSTIC")
print("=" * 65)

client = Adaption()

print("\nDownloading CSV export...")
response = client.datasets.download(
    DATASET_ID,
    file_format="csv"
)

response.write_to_file(str(OUTPUT))

print("Saved:", OUTPUT)

with OUTPUT.open("r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    print("\nCSV COLUMNS:")
    print(reader.fieldnames)

    rows = list(reader)

print("\nTotal rows:", len(rows))

for field in [
    "enhanced_prompt",
    "original_prompt",
    "prompt",
    "enhanced_completion",
    "original_completion",
    "completion",
]:
    if field in (reader.fieldnames or []):
        count = sum(
            bool((row.get(field) or "").strip())
            for row in rows
        )
        print(f"{field}: {count}/{len(rows)} non-empty")

print("\nFIRST ROW:")
if rows:
    for key, value in rows[0].items():
        print(f"\n{key}: {str(value)[:500]}")

print("\nCSV DIAGNOSTIC COMPLETED")