import json
from pathlib import Path

src = Path("data/adaption/manufacturing_knowledge_curated_v7.jsonl")
dst = Path("data/adaption/manufacturing_knowledge_curated_v8.jsonl")

if dst.exists():
    raise SystemExit("SAFETY STOP: V8 already exists.")

records = [json.loads(x) for x in src.read_text(encoding="utf-8").splitlines() if x.strip()]

if len(records) != 1000:
    raise SystemExit("SAFETY STOP: Expected 1000 records.")

patches = {
    118: [
        (
            "In a multi-belt drive, if one belt is damaged (as observed), it introduces a periodic disturbance at its own rotational frequency.",
            "In a multi-belt drive, an individual belt fault may introduce a periodic disturbance, but the available observations do not establish that such a fault is present."
        ),
        (
            "rather, it indicates the *source* of the vibration contains energy at those multiples due to the severity of the mechanical defect.",
            "rather, it indicates that the measured vibration contains energy at those multiples. The source and severity require further investigation."
        ),
        (
            "Look for the specific belt identified by the strobe for signs of cracking, glazing, missing cogs, or uneven wear.",
            "Inspect each belt for cracking, glazing, missing cogs, or uneven wear; do not identify a defective belt solely from the stroboscopic observation."
        ),
        (
            "Misaligned sheaves are a common root cause for the type of uneven wear that leads to the symptoms observed.",
            "Sheave misalignment can contribute to uneven belt wear and should be checked against the drive manufacturer's tolerances."
        ),
        (
            "It does not account for potential electrical issues that could mimic mechanical vibration, The harmonic pattern alone does not establish a mechanical belt fault.",
            "It does not rule out electrical issues or other sources that could produce similar vibration. The harmonic pattern alone does not establish a mechanical belt fault."
        ),
    ],
    400: [
        (
            "The high viscosity prevents flow, while the restrictive piping ensures that even if the oil were thinner, the pressure drop might still be marginal.",
            "The high viscosity may impair pump filling, while the intake geometry may add pressure losses. Their individual contributions require verification under the actual operating conditions."
        ),
        (
            "Persists regardless of temperature if the geometric restriction remains; may worsen slightly with lower viscosity if vapor pressure changes, but primarily flow-limited.",
            "The effect of a geometric restriction depends on flow, fluid properties, and operating conditions, including temperature."
        ),
        (
            "Do not attempt to restart the pump immediately, as doing so risks catastrophic seizure of the gear set or shaft failure.",
            "Do not restart the pump until the cause of the zero-flow condition has been assessed and the responsible personnel have authorized restart."
        ),
    ],
    909: [
        (
            "The distinction relies on the temporal spacing and amplitude of the acceleration pulses:",
            "Assessment should consider the temporal pattern and amplitude of acceleration signals, together with operating conditions and measurement limitations:"
        ),
        (
            "Confirm the diagnosis by inspecting the pump performance curve against current operating conditions (flow and head) to verify if the pump is operating in a low-NPSH region.",
            "Compare the actual flow and head with the pump curve and assess available NPSH against the manufacturer's required NPSH, including applicable margins. This helps evaluate whether suction conditions support the cavitation hypothesis but does not confirm cavitation on its own."
        ),
    ],
}

for row, replacements in patches.items():
    text = records[row - 1]["enhanced_completion"]
    for old, new in replacements:
        count = text.count(old)
        if count != 1:
            raise SystemExit(
                f"SAFETY STOP: Row {row}: expected one match, found {count}: {old[:120]}"
            )
        text = text.replace(old, new, 1)
    records[row - 1]["enhanced_completion"] = text

with dst.open("w", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

check = [json.loads(x) for x in dst.read_text(encoding="utf-8").splitlines() if x.strip()]
assert len(check) == 1000

for i, (before, after) in enumerate(zip(records, check), 1):
    assert before == after, f"Output verification failed at row {i}"

print("V8 CREATED:", dst)
print("Records:", len(check))
print("Modified rows:", sorted(patches))
print("Validation: PASSED")
