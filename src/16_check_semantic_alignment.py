
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data/adaption/manufacturing_knowledge_recovery_candidate.jsonl"

with FILE.open("r", encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()]

prompts = [r["prompt"] for r in rows]
completions = [r["completion"] for r in rows]

print("Rows:", len(rows))
print("Calculating local TF-IDF similarity...")

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    max_features=30000
)

combined = prompts + completions
matrix = vectorizer.fit_transform(combined)

prompt_matrix = matrix[:len(rows)]
completion_matrix = matrix[len(rows):]

scores = [
    float(cosine_similarity(
        prompt_matrix[i],
        completion_matrix[i]
    )[0][0])
    for i in range(len(rows))
]

ranked = sorted(enumerate(scores), key=lambda x: x[1])

print("\nSIMILARITY SUMMARY")
print("Mean:", round(sum(scores) / len(scores), 4))
print("Below 0.05:", sum(s < 0.05 for s in scores))
print("Below 0.10:", sum(s < 0.10 for s in scores))
print("Below 0.20:", sum(s < 0.20 for s in scores))

print("\n20 LOWEST-SCORING PAIRS")
for index, score in ranked[:20]:
    print("\n" + "=" * 60)
    print("Row:", index + 1)
    print("Similarity:", round(score, 4))
    print("PROMPT:", prompts[index][:350])
    print("COMPLETION:", completions[index][:450])

print("\nSCREENING COMPLETED")
