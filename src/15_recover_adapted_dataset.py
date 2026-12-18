
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

ORIGINAL = ROOT / "data/adaption/manufacturing_knowledge.jsonl"
ADAPTED = ROOT / "data/adaption/manufacturing_knowledge_adapted.jsonl"
OUTPUT = ROOT / "data/adaption/manufacturing_knowledge_recovery_candidate.jsonl"


def load_jsonl(path):
    with path.open("r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


print("=" * 65)
print("FACTORYMIND AI - DATASET RECOVERY CHECK")
print("=" * 65)

original = load_jsonl(ORIGINAL)
adapted = load_jsonl(ADAPTED)

print("Original rows:", len(original))
print("Adapted rows:", len(adapted))

if len(original) != len(adapted):
    raise SystemExit("STOP: Row counts differ. Recovery is unsafe.")

candidate = []

for index, (source, result) in enumerate(zip(original, adapted)):
    prompt = source.get("enhanced_prompt")
    completion = result.get("enhanced_completion")

    if not isinstance(prompt, str) or not prompt.strip():
        raise SystemExit(f"STOP: Missing original prompt at row {index}")

    if not isinstance(completion, str) or not completion.strip():
        raise SystemExit(f"STOP: Missing adapted completion at row {index}")

    candidate.append({
        "prompt": prompt,
        "completion": completion
    })

print("\nROW ALIGNMENT SAMPLES")
for i in range(min(5, len(candidate))):
    print(f"\n--- ROW {i + 1} ---")
    print("PROMPT:", candidate[i]["prompt"][:450])
    print("ADAPTED COMPLETION:", candidate[i]["completion"][:700])

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", encoding="utf-8") as f:
    for row in candidate:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

print("\nRECOVERY CANDIDATE CREATED")
print("Path:", OUTPUT)
print("Rows:", len(candidate))
print("Fields: prompt, completion")
print("Original and adapted files were not modified.")
print("\nIMPORTANT: Pairing assumes row order was preserved.")
print("Inspect the samples before using this candidate for training.")
