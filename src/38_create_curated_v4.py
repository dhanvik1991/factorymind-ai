import json
from pathlib import Path

SOURCE = Path("data/adaption/manufacturing_knowledge_curated_v3.jsonl")
OUTPUT = Path("data/adaption/manufacturing_knowledge_curated_v4.jsonl")

if OUTPUT.exists():
    raise SystemExit("SAFETY STOP: V4 already exists.")

records = [
    json.loads(line)
    for line in SOURCE.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

def patch(row, old, new):
    field = "enhanced_completion"
    text = records[row - 1][field]

    if text.count(old) != 1:
        raise ValueError(
            f"Row {row}: expected one match, found {text.count(old)}"
        )

    records[row - 1][field] = text.replace(old, new, 1)


# ROW 2: Avoid calling an uncalibrated score a probability.
patch(
    2,
    "a high-probability failure alert (0.85) from the AI model",
    "a model alert accompanied by a supplied score of 0.85"
)

# ROW 3: Qualify the root-cause inference.
patch(
    3,
    "While the data strongly suggests mechanical friction or load issues, **an AI prediction or telemetry trend does not prove machine failure.**",
    "The observed trends are consistent with several possible causes, including mechanical friction, changing process load and sensor error. **An AI prediction or telemetry trend does not prove machine failure.**"
)

# ROW 7: Remove unsupported inference about internal bearing heat.
patch(
    7,
    "However, if the torque isn't rising, the heat source is likely internal to the spindle assembly (bearings) rather than the cutting interface, or the tool wear is causing thermal expansion that is now affecting bearing clearances.",
    "Stable torque does not identify the heat source. Possible explanations include spindle friction, tool/workpiece interaction, process conditions or measurement error. Further measurements are needed to distinguish these possibilities."
)

# ROW 13: Qualify the opening diagnosis.
patch(
    13,
    "The reported BPFO harmonics, sidebands and elevated acceleration are concerning for a developed outer-race bearing defect.",
    "If validated against the raw measurements, the reported BPFO-related components and elevated acceleration may support a bearing-fault hypothesis. They do not establish defect location or severity on their own."
)

patch(
    13,
    "The presence of the Ball Pass Frequency Outer Race (BPFO) at 160.5 Hz with emerging harmonics in the low-frequency velocity spectrum indicates the defect has grown beyond the microscopic level and is generating significant mechanical impact energy.",
    "A reported Ball Pass Frequency Outer Race (BPFO) component at 160.5 Hz with harmonics may be consistent with an outer-race-related vibration signature. Its interpretation requires confirmation of bearing geometry, shaft speed, spectral resolution and measurement quality."
)

patch(
    13,
    "The appearance of sidebands around the BPFO confirms amplitude modulation, suggesting the defect is interacting with the load zone or that there is associated looseness.",
    "Sidebands around the BPFO may indicate amplitude modulation. Possible explanations include load-zone effects, looseness or other modulation sources; the pattern should be assessed against the raw signal and operating conditions."
)

patch(
    13,
    "The high acceleration energy (9.5 g RMS) combined with waveform truncation indicates severe impacting and potential movement restriction within the bearing assembly.",
    "The reported acceleration level of 9.5 g RMS warrants investigation, but its severity cannot be determined without sensor location, frequency band, measurement settings and a suitable baseline. Waveform truncation also requires checking for acquisition clipping or processing artifacts."
)

patch(
    13,
    "Physical inspection of similar cases with these specific spectral signatures typically reveals deep spalling or tracks on both the inner and outer races, often caused by cage contact or severe lubrication breakdown.",
    "Do not infer damage to both races or a particular physical failure mechanism from this description alone. Confirm the condition through appropriate inspection and review of the bearing's operating and maintenance history."
)

patch(
    13,
    "While high temperature was noted prior to analysis, it is a secondary symptom resulting from the friction and energy dissipation of the mechanical defect identified in the vibration spectrum.",
    "High temperature was also reported, but its relationship to the vibration findings has not been established. Verify the temperature measurement and investigate possible thermal and mechanical causes independently."
)

# Validate before writing.
if len(records) != 1000:
    raise SystemExit(f"Expected 1000 records, found {len(records)}")

for index, record in enumerate(records, 1):
    for field in ("enhanced_prompt", "enhanced_completion"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise SystemExit(f"Invalid {field} in row {index}")

with OUTPUT.open("x", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

print("V4 CREATED")
print("Records:", len(records))
print("Source v3 preserved:", SOURCE.exists())
print("Output:", OUTPUT)
print("Validation: PASSED")
