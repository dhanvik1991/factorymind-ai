
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data/adaption/manufacturing_knowledge.jsonl"

with FILE.open("r", encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()]

prompts = [r["enhanced_prompt"] for r in rows]
completions = [r["enhanced_completion"] for r in rows]

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=30000
)

matrix = vectorizer.fit_transform(prompts + completions)
n = len(rows)

scores = [
    float(cosine_similarity(matrix[i], matrix[n+i])[0][0])
    for i in range(n)
]

print("=" * 60)
print("FACTORYMIND AI - ORIGINAL DATASET ALIGNMENT")
print("=" * 60)
print("Rows:", n)
print("Mean similarity:", round(sum(scores) / n, 4))
print("Below 0.05:", sum(s < 0.05 for s in scores))
print("Below 0.10:", sum(s < 0.10 for s in scores))

print("\n20 LOWEST-SCORING ORIGINAL PAIRS")

for i in sorted(range(n), key=lambda x: scores[x])[:20]:
    print("\n" + "=" * 60)
    print("Row:", i + 1)
    print("Similarity:", round(scores[i], 4))
    print("PROMPT:", prompts[i][:350])
    print("COMPLETION:", completions[i][:450])

print("\nORIGINAL DATASET CHECK COMPLETED")
