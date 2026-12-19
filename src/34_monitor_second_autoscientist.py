import json
from pathlib import Path
from adaption import Adaption

EXPERIMENT_ID = "5fe00435-26a1-4b62-be87-f5f507ef5f6a"

client = Adaption()

result = client.autoscientist.get(EXPERIMENT_ID)
data = result.model_dump(mode="json")

Path("reports").mkdir(exist_ok=True)
Path("reports/autoscientist_second_latest.json").write_text(
    json.dumps(data, indent=2, default=str),
    encoding="utf-8",
)

print("=" * 60)
print("FACTORYMIND AI — SECOND TRAINING STATUS")
print("=" * 60)

for key in [
    "id", "status", "iterations_completed", "max_iterations",
    "best_win_rate", "best_accuracy", "completed_at",
    "download_available", "error", "column_mapping"
]:
    print(f"{key}: {data.get(key)}")

print("\nSaved: reports/autoscientist_second_latest.json")
