
import json
from pathlib import Path
from adaption import Adaption

ROOT = Path(__file__).resolve().parent.parent

ORIGINAL_FILE = ROOT / "data/adaption/manufacturing_knowledge.jsonl"
ADAPTED_FILE = ROOT / "data/adaption/manufacturing_knowledge_adapted.jsonl"

DATASET_ID = "3f94406f-7b0c-4dff-b04a-301d06f42876"


def load_jsonl(path):
    with path.open("r", encoding="utf-8") as file:
        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


print("=" * 65)
print("FACTORYMIND AI - ADAPTED DATA DIAGNOSTICS")
print("=" * 65)

original = load_jsonl(ORIGINAL_FILE)
adapted = load_jsonl(ADAPTED_FILE)

print("\nORIGINAL DATASET")
print("Rows:", len(original))

print("\nOriginal first record:")
print(json.dumps(original[0], indent=2, ensure_ascii=False)[:2000])

print("\nADAPTED DATASET")
print("Rows:", len(adapted))

print("\nFIELD COMPLETENESS")

fields = [
    "prompt",
    "original_prompt",
    "enhanced_prompt",
    "completion",
    "original_completion",
    "enhanced_completion",
]

for field in fields:
    count = sum(
        isinstance(row.get(field), str) and bool(row[field].strip())
        for row in adapted
    )
    print(f"{field}: {count}/{len(adapted)} non-empty")

print("\nADAPTED FIRST RECORD:")
print(json.dumps(adapted[0], indent=2, ensure_ascii=False)[:3000])

print("\nFETCHING DATASET METADATA")

client = Adaption()
dataset = client.datasets.get(DATASET_ID)

if hasattr(dataset, "model_dump"):
    metadata = dataset.model_dump(mode="json")
    print(json.dumps(metadata, indent=2, ensure_ascii=False, default=str)[:7000])
else:
    print(dataset)

print("\nDIAGNOSTICS COMPLETED")
