
import json
from pathlib import Path
from adaption import Adaption

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_ID = "fe5a393c-92fa-45e3-bb6d-4ac03452944e"

REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = REPORT_DIR / "adaptive_data_run_response.json"

client = Adaption()

column_mapping = {
    "prompt": "enhanced_prompt",
    "completion": "enhanced_completion",
}

job_specification = {
    "max_rows": 1000
}

print("=" * 65)
print("FACTORYMIND AI - ADAPTIVE DATA PROCESSING")
print("=" * 65)

print("\nDataset ID:", DATASET_ID)
print("Rows requested: 1000")
print("Prompt column: enhanced_prompt")
print("Completion column: enhanced_completion")

print("\nStarting actual Adaptive Data processing...")
print("This is NOT an estimate request.")
print("Do not run this script again while the job is processing.")

response = client.datasets.adapt(
    DATASET_ID,
    column_mapping=column_mapping,
    job_specification=job_specification,
    estimate=False,
)

if hasattr(response, "model_dump"):
    response_data = response.model_dump(mode="json")
else:
    response_data = str(response)

if isinstance(response_data, dict):
    OUTPUT_FILE.write_text(
        json.dumps(response_data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
else:
    OUTPUT_FILE.write_text(response_data, encoding="utf-8")

print("\nADAPTIVE DATA RESPONSE")
print(json.dumps(response_data, indent=2, ensure_ascii=False)
      if isinstance(response_data, dict) else response_data)

print("\nResponse saved to:", OUTPUT_FILE)
print("\nIMPORTANT:")
print("Save the run ID and status from the response.")
print("Do not start another adaptation request.")
