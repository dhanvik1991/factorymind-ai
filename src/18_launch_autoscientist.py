import json
import os
from pathlib import Path
from adaption import Adaption

DATASET_ID = "fe5a393c-92fa-45e3-bb6d-4ac03452944e"
MODEL = "Qwen/Qwen3.5-2B"

OUTPUT = Path("reports/autoscientist_run_response.json")

if OUTPUT.exists():
    print("SAFETY STOP: A previous run response already exists.")
    print("Inspect it before attempting another training launch.")
    raise SystemExit(1)

client = Adaption()

print("=" * 60)
print("FACTORYMIND AI - AUTOSCIENTIST TRAINING")
print("=" * 60)
print("Dataset:", DATASET_ID)
print("Model:", MODEL)
print("Iterations: 1")
print("Domain augmentation: 0")
print("General augmentation: 0")
print("\nLaunching training...")

try:
    response = client.autoscientist.create(
        dataset_id=DATASET_ID,
        model=MODEL,
        training_method="instruction",
        data_format="instruction",
        augmentation_domain_rows=0,
        augmentation_general_rows=0,
        max_iterations=1,
        idempotency_key="factorymind-qwen35-2b-initial-run"
    )

    print("\nTRAINING RESPONSE:")
    print(response)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w") as f:
        json.dump(response.model_dump(mode="json"), f, indent=2)

    print("\nRun response saved to:", OUTPUT)

except Exception as e:
    print("\nTRAINING REQUEST ERROR:")
    print(repr(e))
    print("\nCheck the Adaption dashboard before retrying.")
