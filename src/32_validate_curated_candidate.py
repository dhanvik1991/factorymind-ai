import json
import hashlib
from pathlib import Path
from collections import Counter

original = Path("data/adaption/manufacturing_knowledge.jsonl")
candidate = Path("data/adaption/manufacturing_knowledge_curated_v1.jsonl")

def load(path):
    records = []
    errors = []

    for line_no, line in enumerate(
        path.read_text(encoding="utf-8").splitlines(), start=1
    ):
        if not line.strip():
            continue
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError as exc:
            errors.append((line_no, str(exc)))

    return records, errors

source, source_errors = load(original)
curated, curated_errors = load(candidate)

print("=" * 70)
print("FACTORYMIND CURATED DATASET VALIDATION")
print("=" * 70)

print("Original records:", len(source))
print("Candidate records:", len(curated))
print("Original JSON errors:", len(source_errors))
print("Candidate JSON errors:", len(curated_errors))

assert not source_errors
assert not curated_errors
assert len(source) == len(curated) == 1000

required = ["enhanced_prompt", "enhanced_completion"]
missing = []

for i, record in enumerate(curated, start=1):
    for key in required:
        if not isinstance(record.get(key), str) or not record[key].strip():
            missing.append((i, key))

print("Missing or empty fields:", len(missing))
assert not missing

changed = [
    i for i, (a, b) in enumerate(zip(source, curated), start=1)
    if a != b
]

print("Changed rows:", changed)
assert changed == [3], "Unexpected records were modified."

# Exact prompt duplicate count.
prompts = [r["enhanced_prompt"].strip() for r in curated]
prompt_counts = Counter(prompts)
duplicate_groups = sum(1 for n in prompt_counts.values() if n > 1)

print("Exact duplicate prompt groups:", duplicate_groups)

# Confirm original and candidate are distinct files.
def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

print("Original SHA256:", sha256(original))
print("Candidate SHA256:", sha256(candidate))

print("\nVALIDATION PASSED")
print("Original preserved; only row 3 changed.")
print("This audit does not establish semantic correctness.")
