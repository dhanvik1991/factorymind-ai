import json
import re
from pathlib import Path

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

patterns = [
    r"\bbearing|lubricat|seizure\b",
    r"\bmotor|electrical|voltage|current|winding\b",
    r"\btemperature|thermal|overheat|cooling\b",
    r"\bvibration|acoustic|noise|frequency\b",
    r"\bhydraulic|pneumatic|pressure|pump\b",
    r"\btool wear|cutting tool|machining|workpiece\b",
    r"\bsensor|calibration|measurement|telemetry\b",
    r"\bmodel|prediction|classifier|false positive|recall|precision\b",
    r"\bsafety|lockout|tagout|LOTO|hazard\b",
    r"\bmaintenance|inspection|repair|downtime|CMMS\b",
    r"\bproduction|manufacturing|process control|throughput\b",
]

unclassified = []

for row, record in enumerate(records, start=1):
    prompt = record["enhanced_prompt"]

    if not any(re.search(p, prompt, re.IGNORECASE) for p in patterns):
        unclassified.append((row, prompt))

print("UNCLASSIFIED RECORDS:", len(unclassified))

for row, prompt in unclassified:
    print("\n" + "=" * 70)
    print("ROW:", row)
    print(prompt)

print("\nREAD-ONLY REVIEW. ORIGINAL DATASET UNCHANGED.")
