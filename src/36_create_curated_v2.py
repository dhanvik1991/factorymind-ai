import json
from pathlib import Path

SOURCE = Path("data/adaption/manufacturing_knowledge_curated_v1.jsonl")
OUTPUT = Path("data/adaption/manufacturing_knowledge_curated_v2.jsonl")

if not SOURCE.exists():
    raise SystemExit(f"Missing source dataset: {SOURCE}")

if OUTPUT.exists():
    raise SystemExit(
        f"SAFETY STOP: {OUTPUT} already exists. "
        "Inspect it before attempting another creation."
    )

records = [
    json.loads(line)
    for line in SOURCE.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

if len(records) != 1000:
    raise SystemExit(f"Expected 1000 records; found {len(records)}")

# Save original records for an exact change audit.
originals = {
    row: {
        "prompt": records[row - 1]["enhanced_prompt"],
        "completion": records[row - 1]["enhanced_completion"],
    }
    for row in [2, 3, 7, 13, 20]
}

def replace_once(text, old, new, row, field):
    count = text.count(old)
    if count != 1:
        raise ValueError(
            f"Row {row}: expected exactly one matching passage "
            f"in {field}; found {count}"
        )
    return text.replace(old, new, 1)


# ---------------------------------------------------------
# ROW 2: Clarify that the supplied 0.85 score is unverified.
# ---------------------------------------------------------
r = records[1]
r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    "A score of 0.85 indicates a high statistical likelihood based on training patterns, not a proven physical fact.",
    (
        "The value 0.85 is a score supplied in this scenario. "
        "Its meaning depends on the model, training data, calibration "
        "and decision threshold. Do not interpret it as an 85% "
        "real-world probability of machine failure unless those "
        "properties have been independently established."
    ),
    2,
    "enhanced_completion",
)


# ---------------------------------------------------------
# ROW 3: Make emergency response conditional on actual danger.
# ---------------------------------------------------------
r = records[2]
r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "**Immediate Action:** Cease operation immediately. "
        "Do not attempt to restart until a full mechanical inspection "
        "and lockout/tagout (LOTO) procedure are completed."
    ),
    (
        "**Immediate Action:** Treat the temperature rise, speed drop "
        "and torque increase as a potentially serious anomaly. If there "
        "is immediate danger to personnel or an uncontrolled hazardous "
        "condition, use the site's emergency-stop procedure. Otherwise, "
        "stop the machine using the approved operating procedure where "
        "safe. Notify the supervisor, prevent unauthorized restart, "
        "and apply the site's energy-isolation and LOTO procedure "
        "before inspection. Do not restart until the cause and "
        "return-to-service criteria have been assessed."
    ),
    3,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The 23 K rise over 30 minutes indicates a positive feedback loop. "
        "As components heat up, lubrication viscosity may decrease "
        "(or carbonize), increasing friction, which generates more heat. "
        "This is the \"thermal runaway\" mechanism, typically occurring "
        "at the point of friction (e.g., a failing bearing, lack of "
        "lubrication, or tool galling)."
    ),
    (
        "The 23 K rise over 30 minutes is a significant reported trend "
        "that warrants prompt verification. Friction, lubrication "
        "problems, tool damage, changing process load or sensor error "
        "are possible explanations. The available readings alone do "
        "not establish thermal runaway or identify a confirmed root cause."
    ),
    3,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The observed parameter shifts indicate a critical stress threshold "
        "has been crossed."
    ),
    (
        "The observed parameter shifts indicate a potentially serious "
        "operating anomaly. Whether a critical limit has been crossed "
        "must be determined using verified measurements and the "
        "manufacturer's operating limits."
    ),
    3,
    "enhanced_completion",
)


# ---------------------------------------------------------
# ROW 7: Remove unsupported claims about AI4I recognizing
# a specific bearing-failure signature.
# ---------------------------------------------------------
r = records[6]
r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The AI4I 2020 dataset is synthetic and designed to train models "
        "on patterns like this. A prediction of 0.85 (target 1) suggests "
        "the model recognizes the specific signature of "
        "\"high temperature + stable torque + moderate wear\" "
        "as a precursor to failure. **Crucially, this AI prediction "
        "is a probability, not proof of failure.** It indicates a high "
        "likelihood based on training patterns, but it does not replace "
        "physical verification."
    ),
    (
        "The AI4I 2020 dataset is synthetic. The supplied score of 0.85 "
        "does not establish that the model has recognized a bearing-fault "
        "signature. Its interpretation depends on the model's training, "
        "calibration and validation. Treat it as an alert requiring "
        "independent verification, not proof of failure."
    ),
    7,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "**Stop the Cycle:** Halt the machine immediately via the "
        "emergency stop or cycle hold."
    ),
    (
        "**Stop the Cycle:** If immediate danger exists, use the site's "
        "emergency-stop procedure. Otherwise, use the approved operating "
        "stop procedure where safe. Follow site rules before inspection."
    ),
    7,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The combination of elevated process temperature and a high AI "
        "failure probability warrants treating this as a real threat, "
        "despite stable torque. Correlation between temperature and "
        "failure is strong here, even if torque causation is not yet obvious."
    ),
    (
        "The elevated process temperature warrants investigation, but "
        "does not by itself establish bearing failure. Stable speed and "
        "torque do not rule out a developing fault. Verify the temperature "
        "sensor, compare readings with historical operating conditions "
        "and manufacturer limits, and use appropriate vibration and "
        "lubrication checks before reaching a diagnosis."
    ),
    7,
    "enhanced_completion",
)


# ---------------------------------------------------------
# ROW 13: Qualify bearing fault stage and inner-race claims.
# ---------------------------------------------------------
r = records[12]
r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The NU316 Drive End bearing is in an advanced stage of failure "
        "(Stage 3), characterized by extensive wear on the outer race "
        "and likely significant damage to the inner race."
    ),
    (
        "The reported BPFO harmonics, sidebands and elevated acceleration "
        "are concerning for a developed outer-race bearing defect. "
        "However, the exact fault stage and the presence of inner-race "
        "damage cannot be confirmed from these observations alone."
    ),
    13,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The existence of multiple harmonics of the BPFO is a critical "
        "indicator of severity; typically, the presence of three or more "
        "harmonics suggests the defect is well-developed."
    ),
    (
        "Multiple BPFO harmonics can support the interpretation of a "
        "bearing defect, but their number alone does not establish a "
        "universal severity stage. Consider signal quality, operating "
        "conditions, bearing geometry and applicable vibration criteria."
    ),
    13,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "The truncation of the acceleration waveform is a sign of "
        "non-linear behavior, often caused by the rolling elements "
        "hitting a severe defect edge or physical restriction within "
        "the bearing clearance, leading to high-peak impacts that "
        "exceed the linear range of normal operation."
    ),
    (
        "Waveform truncation can result from measurement clipping, "
        "instrument range limitations or signal-processing issues, "
        "as well as severe impacts. Check the acquisition range, "
        "sensor mounting and raw waveform before attributing it "
        "to bearing damage."
    ),
    13,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "Immediate shutdown and replacement of the Drive End (NU316) "
        "bearing are required. Operating the motor in this condition "
        "poses a high risk of imminent catastrophic failure, which could "
        "lead to secondary damage to the shaft, housing, or coupled "
        "compressor. Do not attempt to extend run-time or simply "
        "re-lubricate, as the structural integrity of the races "
        "is already compromised."
    ),
    (
        "Arrange prompt assessment by the responsible reliability and "
        "maintenance engineers. Given the reported vibration condition, "
        "they should determine whether continued operation is permissible "
        "under site risk controls and OEM limits. If operation is judged "
        "unsafe, take the equipment out of service using the approved "
        "shutdown and isolation procedure. Confirm the bearing condition "
        "through appropriate inspection before deciding on replacement."
    ),
    13,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "**Fact:** These specific patterns correlate with Stage 3 bearing "
        "wear where race damage is significant."
    ),
    (
        "**Interpretation:** These patterns can be consistent with a "
        "developed bearing defect, but they do not independently confirm "
        "a specific fault stage or the extent of race damage."
    ),
    13,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "**Possibility:** While the spectrum strongly points to outer race "
        "issues (BPFO), the presence of inner race damage is highly "
        "probable given the severity, even if the Inner Race Frequency "
        "(BPFI) harmonics are less distinct due to signal attenuation paths."
    ),
    (
        "**Possibility:** The spectrum is consistent with an outer-race "
        "defect. Inner-race damage remains unconfirmed unless supported "
        "by additional diagnostic evidence, such as BPFI-related features "
        "or physical inspection."
    ),
    13,
    "enhanced_completion",
)


# ---------------------------------------------------------
# ROW 20: Correct belt seating warning and pressure checks.
# ---------------------------------------------------------
r = records[19]
r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "Ensure the belt is fully seated in the grooves; a \"half-on\" "
        "belt will fail immediately upon startup. Reduce center distance "
        "further if necessary to slip the belt on easily."
    ),
    (
        "Ensure the belt is fully seated in the specified grooves before "
        "operation. Incorrect seating can cause belt damage, derailment "
        "or sudden failure. Install it by adjusting the center distance "
        "or tensioning mechanism as specified by the OEM; never force "
        "the belt onto the sheaves."
    ),
    20,
    "enhanced_completion",
)

r["enhanced_completion"] = replace_once(
    r["enhanced_completion"],
    (
        "Open a bleed valve or disconnect a fitting downstream of the "
        "isolation point (using caution and appropriate containment "
        "for fluids)."
    ),
    (
        "Use the designated bleed or drain points and the site's "
        "approved verification procedure. Do not loosen or disconnect "
        "a fitting merely to test for residual pressure."
    ),
    20,
    "enhanced_completion",
)

# ---------------------------------------------------------
# Validate changes before writing.
# ---------------------------------------------------------
changed_rows = []

for index, record in enumerate(records, start=1):
    before = originals.get(index)

    if before:
        changed = (
            record["enhanced_prompt"] != before["prompt"]
            or record["enhanced_completion"] != before["completion"]
        )
        if changed:
            changed_rows.append(index)

if changed_rows != [2, 3, 7, 13, 20]:
    raise SystemExit(f"Unexpected changed rows: {changed_rows}")

for index, record in enumerate(records, start=1):
    for field in ("enhanced_prompt", "enhanced_completion"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise SystemExit(f"Invalid or empty {field} in row {index}")

with OUTPUT.open("x", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

print("CURATED V2 CREATED")
print("Records:", len(records))
print("Modified rows:", changed_rows)
print("Original v1 preserved:", SOURCE.exists())
print("Output:", OUTPUT)
print("Validation: PASSED")
