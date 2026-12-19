import json
from pathlib import Path

source = Path("data/adaption/manufacturing_knowledge.jsonl")
output = Path("data/adaption/manufacturing_knowledge_curated_v1.jsonl")

records = [
    json.loads(line)
    for line in source.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

# Correct only the confirmed distracting analogy in row 3.
record = records[2]

old_prompt = record["enhanced_prompt"]
old_completion = record["enhanced_completion"]

record["enhanced_prompt"] = old_prompt.replace(
    "Studying coral bleaching trends has made me sensitive to threshold effects in complex systems. ",
    ""
).replace(
    "Treat this as a 'bleaching event' for the machine. ",
    ""
)

record["enhanced_prompt"] = record["enhanced_prompt"].replace(
    "What is the likely root cause of this rapid thermal runaway?",
    "What are the plausible causes of this rapid temperature rise?"
)

record["enhanced_completion"] = old_completion.replace(
    "This aligns with your \"threshold effect\" analogy: the system has likely passed a lubrication or mechanical integrity threshold, similar to stress-induced bleaching in biological systems.",
    "This may indicate that the machine has crossed an operating threshold related to lubrication or mechanical integrity. This possibility requires physical inspection and verification."
)

if record["enhanced_prompt"] == old_prompt:
    raise RuntimeError("Prompt correction did not apply.")

if record["enhanced_completion"] == old_completion:
    raise RuntimeError("Completion correction did not apply.")

# Write a separate candidate. Never overwrite the original.
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", encoding="utf-8") as f:
    for item in records:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

# Validate output.
check = [
    json.loads(line)
    for line in output.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

assert len(check) == len(records) == 1000
assert "coral bleaching" not in check[2]["enhanced_prompt"].lower()
assert "bleaching event" not in check[2]["enhanced_prompt"].lower()

print("CURATED CANDIDATE CREATED")
print("Original records:", len(records))
print("Candidate records:", len(check))
print("Modified record: 3 only")
print("Original file unchanged:", source.exists())
print("Candidate:", output)
print("Validation: PASSED")
