from pathlib import Path
from adaption import Adaption

EXPERIMENT_ID = "5fe00435-26a1-4b62-be87-f5f507ef5f6a"

OUTPUT_DIR = Path("models/autoscientist")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "factorymind_lora_adapter_run2.tar.zst"

if OUTPUT_FILE.exists():
    print("SAFETY STOP: Second adapter already exists.")
    print("Inspect the existing file before downloading again.")
    raise SystemExit(1)

client = Adaption()

print("=" * 60)
print("FACTORYMIND AI - SECOND MODEL DOWNLOAD")
print("=" * 60)

print("Experiment:", EXPERIMENT_ID)
print("Downloading best trained model...")

response = client.autoscientist.download(EXPERIMENT_ID)
response.write_to_file(OUTPUT_FILE)

print("\nDOWNLOAD SUCCESSFUL")
print("Saved to:", OUTPUT_FILE.resolve())
print("File size:", round(OUTPUT_FILE.stat().st_size / (1024 * 1024), 2), "MB")
