import json
import re
from pathlib import Path
from collections import Counter

path = Path("data/adaption/manufacturing_knowledge.jsonl")

records = [
    json.loads(line)
    for line in path.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

topics = {
    "Bearing and lubrication": r"\bbearing|lubricat|seizure\b",
    "Motor and electrical": r"\bmotor|electrical|voltage|current|winding\b",
    "Temperature and thermal": r"\btemperature|thermal|overheat|cooling\b",
    "Vibration and acoustics": r"\bvibration|acoustic|noise|frequency\b",
    "Hydraulic and pneumatic": r"\bhydraulic|pneumatic|pressure|pump\b",
    "Tool wear and machining": r"\btool wear|cutting tool|machining|workpiece\b",
    "Sensors and instrumentation": r"\bsensor|calibration|measurement|telemetry\b",
    "AI and model evaluation": r"\bmodel|prediction|classifier|false positive|recall|precision\b",
    "Safety and procedures": r"\bsafety|lockout|tagout|LOTO|hazard\b",
    "Maintenance planning": r"\bmaintenance|inspection|repair|downtime|CMMS\b",
    "Process and production": r"\bproduction|manufacturing|process control|throughput\b",
}

counts = Counter()
examples = {}

for row, record in enumerate(records, start=1):
    prompt = record["enhanced_prompt"].lower()
    matched = False

    for topic, pattern in topics.items():
        if re.search(pattern, prompt, re.IGNORECASE):
            counts[topic] += 1
            examples.setdefault(topic, [])

            if len(examples[topic]) < 2:
                examples[topic].append(row)

            matched = True

    if not matched:
        counts["Unclassified"] += 1

print("=" * 70)
print("PROMPT TOPIC DISTRIBUTION")
print("=" * 70)
print("Total records:", len(records))

for topic, count in counts.most_common():
    print(f"{topic}: {count} ({count / len(records) * 100:.1f}%)")
    if topic in examples:
        print("  Example rows:", examples[topic])

print("\nNote: Categories overlap; percentages do not sum to 100%.")
print("READ-ONLY: original dataset unchanged.")
