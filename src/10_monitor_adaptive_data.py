
import json
import time
from pathlib import Path

from adaption import Adaption

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_ID = "3f94406f-7b0c-4dff-b04a-301d06f42876"

OUTPUT_DIR = PROJECT_ROOT / "data" / "adaption"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "manufacturing_knowledge_adapted.jsonl"

client = Adaption()

print("=" * 65)
print("FACTORYMIND AI - ADAPTIVE DATA MONITOR")
print("=" * 65)

print("\nAdaptive dataset ID:", DATASET_ID)

start_time = time.time()
timeout_seconds = 3600

while True:
    status = client.datasets.get_status(DATASET_ID)

    print("\nCurrent status:", status.status)
    print("Dataset rows:", status.row_count)

    if status.progress:
        print("Progress:", status.progress.percent, "%")
        print(
            "Processed:",
            status.progress.processed_rows,
            "/",
            status.progress.total_rows,
        )

    if status.status == "succeeded":
        print("\nADAPTIVE DATA PROCESSING COMPLETED")
        break

    if status.status == "failed":
        print("\nADAPTIVE DATA PROCESSING FAILED")
        print("Error:", status.error_data)
        raise RuntimeError("Adaptive Data processing failed.")

    if time.time() - start_time > timeout_seconds:
        print("\nMonitoring timeout reached.")
        print("The cloud job may still be running.")
        raise TimeoutError("Check the same dataset ID again later.")

    print("\nChecking again in 10 seconds...")
    time.sleep(10)

print("\nDownloading adapted dataset...")

download = client.datasets.download(
    DATASET_ID,
    file_format="jsonl",
)

download.write_to_file(str(OUTPUT_FILE))

print("\nDOWNLOAD SUCCESSFUL")
print("Saved to:", OUTPUT_FILE)

print("\nFactoryMind Adaptive Data is ready.")
