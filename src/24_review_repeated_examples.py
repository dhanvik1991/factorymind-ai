import json
from pathlib import Path

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

# Representative pairs from the similarity audits (1-based row numbers)
pairs = [
    (641, 814),
    (830, 941),
    (769, 941),
    (399, 480),
    (348, 944),
]

for a, b in pairs:
    x = records[a - 1]
    y = records[b - 1]

    print("\n" + "=" * 75)
    print(f"COMPARING ROWS {a} AND {b}")
    print("=" * 75)

    print("\nPROMPT A:\n", x["enhanced_prompt"][:500])
    print("\nCOMPLETION A:\n", x["enhanced_completion"][:1000])

    print("\nPROMPT B:\n", y["enhanced_prompt"][:500])
    print("\nCOMPLETION B:\n", y["enhanced_completion"][:1000])

print("\nREAD-ONLY REVIEW: original dataset unchanged.")
