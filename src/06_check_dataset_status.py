
import json
import time
from pathlib import Path

from adaption import Adaption


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_ID = "fe5a393c-92fa-45e3-bb6d-4ac03452944e"

OUTPUT_DIR = PROJECT_ROOT / "data" / "adaption"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "manufacturing_knowledge.jsonl"

client = Adaption()


# --------------------------------------------------
# CHECK GENERATION STATUS
# --------------------------------------------------

print("=" * 60)
print("FACTORYMIND AI - DATASET GENERATION MONITOR")
print("=" * 60)

print("\nDataset ID:", DATASET_ID)

start_time = time.time()
timeout_seconds = 3600

while True:

    dataset = client.datasets.get(DATASET_ID)

    status = dataset.status
    row_count = dataset.row_count

    print("\nCurrent status:", status)
    print("Generated rows:", row_count)

    if hasattr(dataset, "progress") and dataset.progress:
        progress = dataset.progress

        print("Progress:", progress.percent, "%")
        print(
            "Processed:",
            progress.processed_rows,
            "/",
            progress.total_rows,
        )

    if status == "succeeded":
        print("\nDATASET GENERATION COMPLETED")
        break

    if status == "failed":
        error = getattr(dataset, "error_data", None)
        print("\nDATASET GENERATION FAILED")
        print("Error:", error)
        raise RuntimeError("Manufacturing dataset generation failed.")

    if time.time() - start_time > timeout_seconds:
        print("\nMonitoring timeout reached.")
        print("Generation may still be running. Check again later.")
        raise TimeoutError("Dataset generation is not yet complete.")

    print("\nChecking again in 10 seconds...")
    time.sleep(10)


# --------------------------------------------------
# DOWNLOAD GENERATED DATASET
# --------------------------------------------------

print("\nDownloading generated dataset...")

download = client.datasets.download(
    DATASET_ID,
    file_format="jsonl",
)

download.write_to_file(str(OUTPUT_FILE))

print("\nDOWNLOAD SUCCESSFUL")
print("Saved to:", OUTPUT_FILE)

print("\nFactoryMind manufacturing dataset is ready.")
