import json
import re
from pathlib import Path
from itertools import combinations

path = Path("data/adaption/manufacturing_knowledge.jsonl")
records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

stop = set("""
the a an and or is are was were we our you your to of in on for
with at by from how what should could would this that it as be
has have does do can may might must
""".split())

def tokens(text):
    words = re.findall(r"[a-z]+", text.lower())
    return {w for w in words if w not in stop and len(w) > 2}

def similarity(a, b):
    if not a or not b:
        return 0
    return len(a & b) / len(a | b)

pairs = []

for i, j in combinations(range(len(records)), 2):
    p1 = tokens(records[i]["enhanced_prompt"])
    p2 = tokens(records[j]["enhanced_prompt"])
    ps = similarity(p1, p2)

    if ps >= 0.65:
        c1 = tokens(records[i]["enhanced_completion"])
        c2 = tokens(records[j]["enhanced_completion"])
        cs = similarity(c1, c2)

        pairs.append((ps, cs, i, j))

print("=" * 65)
print("PROMPT AND COMPLETION REDUNDANCY CHECK")
print("=" * 65)
print("Similar prompt pairs:", len(pairs))

print("\nTOP 20 PAIRS WITH SIMILAR PROMPTS AND COMPLETIONS")

for ps, cs, i, j in sorted(
    pairs, key=lambda x: (x[1], x[0]), reverse=True
)[:20]:
    print(
        f"\nRows {i+1} and {j+1} | "
        f"Prompt similarity={ps:.3f} | "
        f"Completion similarity={cs:.3f}"
    )
    print("Prompt A:", records[i]["enhanced_prompt"][:180])
    print("Prompt B:", records[j]["enhanced_prompt"][:180])

print("\nAUDIT ONLY - ORIGINAL DATASET UNCHANGED")
