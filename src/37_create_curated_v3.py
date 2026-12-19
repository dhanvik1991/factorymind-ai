import json
from pathlib import Path

SOURCE = Path("data/adaption/manufacturing_knowledge_curated_v2.jsonl")
OUTPUT = Path("data/adaption/manufacturing_knowledge_curated_v3.jsonl")

if not SOURCE.exists():
    raise SystemExit("V2 dataset not found.")

if OUTPUT.exists():
    raise SystemExit("SAFETY STOP: V3 already exists.")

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
            f"Row {row}: expected one exact match, found {text.count(old)}"
        )

    records[row - 1][field] = text.replace(old, new, 1)


# ROW 2: Do not assume model training features or behavior.
patch(
    2,
    "The AI may be correlating the thermal/torque state with failure patterns without distinguishing between 'tool-induced load' and 'mechanical failure'.",
    "If the model uses these telemetry features, it may associate some combinations with its training labels. Its actual feature set and learned behavior must be verified; it cannot be assumed to distinguish tool-induced load from mechanical failure."
)

# ROW 3: Remove contradictory unconditional E-stop instruction.
patch(
    3,
    '1.  **Emergency Stop:** Immediately engage the E-Stop to cease all motion. Do not attempt a controlled ramp-down or adjust parameters while the machine is running if thermal runaway is suspected.',
    "1. **Stop safely:** If immediate danger to personnel or an uncontrolled hazardous condition exists, use the site's emergency-stop procedure. Otherwise, use the approved operating stop procedure where safe. Do not approach hazardous moving parts."
)

patch(
    3,
    "**Significance:** This fact isolates the heat source to the machine internals rather than an external ambient environmental spike.",
    "**Significance:** The process temperature is higher than the reported air temperature. This difference alone does not establish an abnormal condition or isolate the heat source. Compare both measurements with the machine's normal operating baseline and sensor specifications."
)

patch(
    3,
    "Do not resume production until the root cause is identified and the thermal runaway condition is resolved.",
    "Do not resume production until the responsible engineering personnel have assessed the anomaly, verified that the equipment meets applicable operating limits, and authorized return to service under site procedures."
)

# ROW 7: Avoid diagnosing bearings from temperature difference alone.
patch(
    7,
    "The scenario presents a classic case where single-parameter monitoring might miss a developing fault, while multi-parameter analysis reveals a high-risk condition. Although the rotational speed (1,450 rpm) and torque (85 Nm) appear stable, the elevated process temperature (315 K) relative to the ambient air temperature (294 K) indicates a significant thermal delta of 21 K. In high-load machining (Type H), such a temperature rise without a corresponding increase in torque often points to increased friction due to lubrication breakdown or early-stage bearing spalling, rather than increased cutting load.",
    "The scenario contains a reported temperature difference of 21 K between process and air measurements, while rotational speed and torque are described as stable. This difference alone does not establish abnormal heating or identify a bearing fault. Compare the readings with the machine's normal operating baseline, sensor locations, calibration and manufacturer limits. Possible explanations include process heat, friction, tool/workpiece interaction or measurement error."
)

patch(
    7,
    "*   **If vibration is normal and lubrication is good:** The temperature spike might be due to a localized hot spot from the tool/workpiece interaction or a sensor drift. Consider replacing the tool (given 185 min wear) and running a short test cycle under supervision with continuous temperature monitoring.",
    "*   **If vibration is normal and lubrication checks show no issue:** The cause remains unresolved. Verify the temperature measurement and process conditions. Do not restart solely on the basis of normal vibration readings; obtain engineering authorization and follow the OEM and site return-to-service procedure."
)

# ROW 13: Remove claims that spectral data confirms exact source/severity.
patch(
    13,
    "The current data shows BPFO harmonics clearly established in the velocity spectrum. This transition marks Stage 3, where the defect size is large enough to generate force waves detectable at lower frequencies.",
    "The reported BPFO harmonics in the velocity spectrum are consistent with a bearing-related defect. However, assigning a particular fault stage requires validated diagnostic criteria and supporting measurements; the spectrum description alone is insufficient to establish Stage 3."
)

patch(
    13,
    "The high-frequency resonance excitation (1.5–2.5 kHz range) works in tandem with the low-frequency harmonics; the former amplifies the impact signal for detection, while the latter confirms the geometric periodicity of the fault. Correlation between the high g-levels and the specific BPFO harmonics confirms the source is the bearing geometry, not general unbalance or misalignment alone.",
    "High-frequency resonance and low-frequency BPFO-related components may provide complementary diagnostic evidence. Their interpretation requires the raw spectrum, acquisition settings, bearing geometry and operating speed. These observations support further bearing investigation but do not, by themselves, exclude unbalance, looseness, misalignment or measurement artifacts."
)

patch(
    13,
    "While the spectral data confirms the *presence* of the fault, determining *why* a bearing replaced six months ago has failed requires checking for improper lubrication quantities, contamination, or misalignment during the previous installation.",
    "If the reported spectral features are validated, they support a bearing-fault hypothesis. Determining the root cause requires physical inspection and review of lubrication, contamination, installation and maintenance history."
)

# ROW 20: Avoid universal retension timing.
patch(
    20,
    "    *   **Fact:** New belts stretch during the initial run-in period. \n    *   **Next Step:** Schedule a follow-up inspection after 24 hours of operation to retension to spec.",
    "    *   **Follow-up:** Some belt types require tension rechecking after an initial run-in period. Follow the belt manufacturer's specified inspection interval and retensioning procedure; do not assume a universal 24-hour interval."
)

# Verify row count and fields.
if len(records) != 1000:
    raise SystemExit(f"Expected 1000 records, found {len(records)}")

for index, record in enumerate(records, start=1):
    for field in ("enhanced_prompt", "enhanced_completion"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise SystemExit(f"Invalid {field} in row {index}")

with OUTPUT.open("x", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

print("CURATED V3 CREATED")
print("Records:", len(records))
print("Source preserved:", SOURCE.exists())
print("Output:", OUTPUT)
print("Validation: PASSED")
