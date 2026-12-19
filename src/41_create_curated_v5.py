import json
from pathlib import Path

SOURCE = Path("data/adaption/manufacturing_knowledge_curated_v4.jsonl")
OUTPUT = Path("data/adaption/manufacturing_knowledge_curated_v5.jsonl")

if OUTPUT.exists():
    raise SystemExit("SAFETY STOP: V5 already exists.")

records = [
    json.loads(line)
    for line in SOURCE.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

def patch(row, old, new):
    field = "enhanced_completion"
    text = records[row - 1][field]

    count = text.count(old)
    if count != 1:
        raise ValueError(
            f"Row {row}: expected one exact match, found {count}"
        )

    records[row - 1][field] = text.replace(old, new, 1)


# ROW 118: Qualify diagnosis and shutdown recommendation.
patch(
    118,
    "**Diagnosis: Bad Drive Belts Confirmed**\n\nYes, the combination of symptoms confirms a bad drive belt issue.",
    "**Diagnosis: Suspected Drive Belt Fault**\n\nThe combination of observations is consistent with a drive-belt problem, but does not conclusively establish the root cause. The apparent freezing observed under stroboscopic illumination can be affected by the strobe frequency. Inspect the belt set and verify the vibration measurements before confirming the diagnosis."
)

patch(
    118,
    "1.  **Immediate Shutdown and Isolation:** Given the critical nature of the cooling pump and the abrupt vibration spike, immediate shutdown is required to prevent secondary damage to bearings, shafts, or the motor.",
    "1.  **Operational Risk Assessment and Shutdown:** The abrupt vibration increase warrants prompt assessment by the responsible operator and maintenance personnel. Compare the reading with the pump manufacturer's limits and site alarm/trip criteria. If a limit is exceeded, the pump shows signs of mechanical distress, or continued operation presents an unacceptable risk, initiate the prescribed controlled shutdown or emergency stop as appropriate. Do not continue operating outside approved limits."
)


# ROW 246: Make the critical-alert response risk-based.
patch(
    246,
    "**Shutdown Point:**  \nThe machine must be safely shut down immediately after the Operator verifies the alert on the HMI or local instrumentation. If physical signs of distress (smoke, sparking) are present alongside the digital alert, an emergency stop may be necessary; otherwise, use the controlled stop button to allow for safe deceleration.",
    "**Shutdown Point:**  \nVerification of the alert triggers immediate escalation to the Production Supervisor and responsible maintenance or engineering personnel. The temperature and torque values in this scenario are alert triggers, not established safe operating limits. Compare the readings with approved OEM limits, site alarm and trip criteria, and the machine's actual operating condition. Initiate a controlled shutdown when required by those criteria or when continued operation cannot be justified by the site risk assessment. Use an emergency stop when an immediate hazard requires it. Do not delay a required shutdown to protect production output."
)


# ROW 400: Remove experimental motor pulsing and generic restart instructions.
patch(
    400,
    "For many industrial hydraulic oils, this may require heating the reservoir to 20–30°C or higher. Use immersion heaters or circulate oil through an external heat exchanger if available. Do not rely on ambient warming if production schedules are tight.",
    "Do not assume a universal reservoir temperature. Determine the required temperature from the actual oil manufacturer's viscosity-temperature data and the pump manufacturer's start-up requirements. Use only an approved oil-heating or conditioning method, with suitable temperature controls and safeguards."
)

patch(
    400,
    "The combination of high viscosity and restrictive geometry lowers the absolute pressure at the pump inlet below the fluid's vapor pressure (or simply prevents flow entirely due to yield stress), exacerbating the starvation.",
    "The combination of high viscosity and restrictive geometry can create excessive inlet pressure loss and prevent adequate pump filling. Confirm the actual inlet pressure and available suction conditions using suitable measurements and the manufacturer's requirements. Do not assume that the fluid has a yield-stress behavior or that vapor formation has been established."
)

patch(
    400,
    "        *   Open all intake and delivery valves fully.\n        *   Set the pressure relief valve to minimum (vent position).\n        *   \"Pulse\" the motor (start and stop immediately) to check for priming indications on the pressure gauge and listen for a reduction in noise.\n        *   If noise persists or flow is not established within seconds, shut down immediately to prevent damage.",
    "        *   Confirm that the oil viscosity is within the pump manufacturer's permitted start-up range.\n        *   Verify the intake line configuration, valve positions, fluid supply, and any required strainers or filters against the approved system design.\n        *   Prime and fill the pump casing using the manufacturer's specified procedure, where required by the pump design.\n        *   Verify that the relief valve and other protective devices are configured according to the approved system procedure. Do not change protective settings as an improvised diagnostic measure.\n        *   Have a qualified operator or maintenance engineer authorize the restart under the site's approved start-up procedure. Monitor inlet pressure, outlet pressure, flow, noise, and temperature. Stop the pump in accordance with the approved procedure if abnormal conditions persist."
)


# ROW 909: Remove unsupported universal thresholds and risky suction throttling.
patch(
    909,
    "The reported vibration signature is indicative of **cavitation**, not a rolling element bearing defect.",
    "The reported random high-frequency noise and vibration are consistent with possible cavitation, but do not establish it conclusively or exclude a rolling-element bearing defect. Compare the measured signal with bearing geometry and calculated defect frequencies, inspect the raw time waveform and spectrum, and evaluate suction conditions, flow, and available NPSH before assigning a root cause."
)

patch(
    909,
    "The recorded peak acceleration of 110 Gs exceeds the threshold where surface erosion damage becomes very likely. While bearing faults can generate high frequencies, the combination of random spacing and amplitudes exceeding 100 Gs in this frequency band is a primary indicator of damaging cavitation.",
    "The reported 110 G peak is a reason to investigate the measurement and operating condition promptly, but it is not a universal cavitation-damage threshold. Interpret acceleration using the sensor's frequency response, mounting, measurement bandwidth, signal processing, equipment baseline, and manufacturer guidance. Random high-frequency impacts may support a cavitation hypothesis, but amplitude alone cannot establish the mechanism or quantify impeller damage."
)

patch(
    909,
    "1.  **Increase Suction Pressure:** If possible, increase the level in the supply tank or slightly throttle a valve on the *suction* side (if system design allows without violating NPSH requirements) to raise the net positive suction head available (NPSHa). *Note: Throttling the suction is generally risky and should only be done if it definitively increases pressure at the impeller eye without causing flow starvation.*",
    "1.  **Review Suction Conditions:** Check supply-tank level, suction-line restrictions, strainers, valve positions, fluid temperature, and possible air ingress. Do not throttle the suction valve as a generic cavitation remedy. Any change to suction-system configuration must be approved by the responsible engineer and remain within the pump manufacturer's operating requirements."
)

patch(
    909,
    "2.  **Reduce Flow Rate:** If the pump is operating far to the right of the BEP (high flow), gently throttle the *discharge* valve to reduce flow. This increases backpressure and can suppress cavitation if the issue is related to low discharge pressure or excessive flow velocities.",
    "2.  **Assess Flow and Operating Point:** Compare actual flow and head with the manufacturer's pump curve and permitted operating range. A qualified operator may adjust the discharge control only where the system design and approved operating procedure permit it. Do not make valve adjustments that could deadhead the pump, cause overheating, or violate minimum-flow requirements."
)

patch(
    909,
    "*   **Immediate Monitoring:** Continue monitoring the acceleration levels. If G-levels rise significantly above 110 Gs or if vibration velocity increases to ISO Zone C or D levels, immediate shutdown is required to prevent catastrophic failure.",
    "*   **Monitoring and Shutdown Criteria:** Continue monitoring vibration and operating conditions against the pump manufacturer's limits and site-specific alarm and trip criteria. Do not use 110 G or an ISO vibration zone as a universal shutdown threshold. If approved trip limits are reached, physical distress is evident, or continued operation presents an unacceptable risk, follow the site's controlled-shutdown or emergency-stop procedure."
)


# Validate the complete dataset before writing.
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

print("V5 CREATED")
print("Records:", len(records))
print("Source v4 preserved:", SOURCE.exists())
print("Output:", OUTPUT)
print("Validation: PASSED")
