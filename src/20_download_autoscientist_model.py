from pathlib import Path
from adaption import Adaption

EXPERIMENT_ID = "82202369-5406-4feb-a054-bd6f5ce5367d"

OUTPUT_DIR = Path("models/autoscientist")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "factorymind_lora_adapter.tar.zst"

client = Adaption()

print("=" * 60)
print("FACTORYMIND AI - MODEL DOWNLOAD")
print("=" * 60)

print("Experiment:", EXPERIMENT_ID)
print("Downloading best trained model...")

response = client.autoscientist.download(EXPERIMENT_ID)

response.write_to_file(OUTPUT_FILE)

print("\nDOWNLOAD SUCCESSFUL")
print("Saved to:", OUTPUT_FILE.resolve())
print("File size:", round(OUTPUT_FILE.stat().st_size / (1024 * 1024), 2), "MB")
