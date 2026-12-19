import json
from pathlib import Path
from adaption import Adaption

DATASET_ID = "eb1a7db5-0b7a-4de6-b629-d2de9034904d"
MODEL = "Qwen/Qwen3.5-2B"

OUTPUT = Path("reports/autoscientist_second_run_response.json")

if OUTPUT.exists():
    print("SAFETY STOP: Second-run response already exists.")
    print("Inspect it before attempting anything else.")
    raise SystemExit(1)

client = Adaption()

print("VERIFYING DATASET...")
dataset = client.datasets.get(DATASET_ID)

print("Status:", dataset.status)
print("Rows:", dataset.row_count)

if str(dataset.status).lower() != "succeeded":
    raise SystemExit("STOP: Dataset is not ready.")

if dataset.row_count != 1000:
    raise SystemExit("STOP: Unexpected dataset row count.")

print("\nLAUNCHING SECOND AUTOSCIENTIST RUN...")
print("Model:", MODEL)
print("Prompt column: original_prompt")
print("Completion column: original_completion")
print("Iterations: 1")
print("Augmentation: disabled")

response = client.autoscientist.create(
    dataset_id=DATASET_ID,
    model=MODEL,
    training_method="instruction",
    data_format="instruction",
    column_mapping={
        "prompt": "original_prompt",
        "completion": "original_completion",
    },
    augmentation_domain_rows=0,
    augmentation_general_rows=0,
    max_iterations=1,
    target_win_rate=0.7,
    idempotency_key="factorymind-qwen35-2b-raw-mapped-run-2",
)

data = response.model_dump(mode="json")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(data, indent=2), encoding="utf-8")

print("\nSECOND TRAINING RUN SUBMITTED")
print(json.dumps(data, indent=2, default=str))
print("\nSaved:", OUTPUT)
