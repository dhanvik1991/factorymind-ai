import json
import re
from pathlib import Path
from collections import Counter
from itertools import combinations

path = Path("data/adaption/manufacturing_knowledge.jsonl")
records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

stop = {
    "the", "a", "an", "and", "or", "is", "are", "was", "were",
    "we", "our", "you", "your", "to", "of", "in", "on", "for",
    "with", "at", "by", "from", "how", "what", "should", "could",
    "would", "this", "that", "it", "as", "be", "has", "have"
}

def tokens(text):
    words = re.findall(r"[a-z]+", text.lower())
    return {w for w in words if w not in stop and len(w) > 2}

def signature(text):
    text = text.lower()
    text = re.sub(r"\b(?:mch|cnc)[-_ ]?\w+\b", " MACHINE_ID ", text)
    text = re.sub(r"\b\d+(?:\.\d+)?\b", " NUMBER ", text)
    words = re.findall(r"[a-z]+|NUMBER|MACHINE_ID", text)
    return " ".join(words[:14])

prompt_sets = [
    tokens(row.get("enhanced_prompt") or "")
    for row in records
]

signatures = Counter(
    signature(row.get("enhanced_prompt") or "")
    for row in records
)

print("=" * 65)
print("FACTORYMIND AI - SCENARIO DIVERSITY AUDIT")
print("=" * 65)

print("\nMOST REPEATED PROMPT OPENINGS")
for phrase, count in signatures.most_common(15):
    print(f"{count:4} records | {phrase[:180]}")

print("\nPOTENTIAL NEAR-DUPLICATE PROMPTS")
pairs = []

for i, j in combinations(range(len(records)), 2):
    a, b = prompt_sets[i], prompt_sets[j]
    if not a or not b:
        continue

    score = len(a & b) / len(a | b)

    if score >= 0.65:
        pairs.append((score, i, j))

for score, i, j in sorted(pairs, reverse=True)[:20]:
    print(f"\nSimilarity: {score:.3f} | Rows {i+1} and {j+1}")
    print("A:", records[i]["enhanced_prompt"][:260].replace("\n", " "))
    print("B:", records[j]["enhanced_prompt"][:260].replace("\n", " "))

print("\nPAIR SUMMARY")
print("Pairs with Jaccard similarity >= 0.65:", len(pairs))

print("\nSELECTED EXAMPLES FOR MANUAL REVIEW")
for index in [1, 2, 6, 15, 189]:
    if index < len(records):
        row = records[index]
        print(f"\n--- ROW {index+1} ---")
        print("PROMPT:", row["enhanced_prompt"][:500])
        print("COMPLETION:", row["enhanced_completion"][:650])

print("\nAUDIT ONLY - NO DATA MODIFIED")
