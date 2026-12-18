import json
from pathlib import Path
from adaption import Adaption

DATASET_ID = "3f94406f-7b0c-4dff-b04a-301d06f42876"

print("=" * 65)
print("FACTORYMIND AI - DETAILED ADAPTIVE DATA EVALUATION")
print("=" * 65)

client = Adaption()

print("\nFetching detailed evaluation...")
evaluation = client.datasets.get_evaluation(DATASET_ID)

if hasattr(evaluation, "model_dump"):
    result = evaluation.model_dump(mode="json")
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
else:
    print(evaluation)

print("\nEvaluation status:", getattr(evaluation, "status", "unknown"))

quality = getattr(evaluation, "quality", None)

if quality:
    print("\nQUALITY DETAILS:")
    if hasattr(quality, "model_dump"):
        print(json.dumps(
            quality.model_dump(mode="json"),
            indent=2,
            ensure_ascii=False,
            default=str
        ))
    else:
        print(quality)
else:
    print("\nDetailed quality information is not available yet.")

print("\nNo new dataset job was started.")
print("DIAGNOSTICS COMPLETED")