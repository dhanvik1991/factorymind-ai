import json
from pathlib import Path
from adaption import Adaption

EXPERIMENT_ID = "82202369-5406-4feb-a054-bd6f5ce5367d"

client = Adaption()

print("=" * 60)
print("FACTORYMIND AI - TRAINING MONITOR")
print("=" * 60)

try:
    result = client.autoscientist.get(EXPERIMENT_ID)

    print("Experiment ID:", result.id)
    print("Status:", result.status)
    print("Model:", result.model)
    print("Iterations completed:", result.iterations_completed)
    print("Maximum iterations:", result.max_iterations)
    print("Best win rate:", result.best_win_rate)
    print("Best accuracy:", result.best_accuracy)
    print("Download available:", result.download_available)
    print("Error:", result.error)

    Path("reports").mkdir(exist_ok=True)

    with open("reports/autoscientist_latest_status.json", "w") as f:
        json.dump(result.model_dump(mode="json"), f, indent=2)

except Exception as e:
    print("Monitoring error:", repr(e))
