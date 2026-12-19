import json
from pathlib import Path

source = Path("data/adaption/manufacturing_knowledge_curated_v5.jsonl")
target = Path("data/adaption/manufacturing_knowledge_curated_v6.jsonl")

if target.exists():
    raise SystemExit("SAFETY STOP: V6 already exists.")

records = [
    json.loads(line)
    for line in source.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

def patch(row_number, old, new):
    record = records[row_number - 1]
    text = record["enhanced_completion"]
    count = text.count(old)

    if count != 1:
        raise SystemExit(
            f"PATCH STOP: row {row_number}, expected 1 match, found {count}"
        )

    record["enhanced_completion"] = text.replace(old, new, 1)

# ROW 118: remove contradictory certainty
patch(
    118,
    'The presence of vibration peaks at 1×, 2×, 3×, and 4× the belt RPM, coupled with unsteady phase readings and the visual confirmation via strobe light of a single belt appearing to "freeze" while others move, aligns precisely with the diagnostic signature for faulty drive belts. The abrupt spike from 0.08 in/sec to 0.25 in/sec indicates a sudden degradation, likely a belt snap, severe slip, or a chunk missing from the belt profile, rather than gradual wear alone.',
    'The harmonic peaks and unsteady phase are compatible with a belt-drive fault, but are not unique to that condition. The abrupt increase from 0.08 in/sec to 0.25 in/sec establishes a significant change that warrants prompt investigation; it does not identify a specific failed component. Check the time waveform, belt and sheave condition, tension, alignment, measurement setup, and other possible mechanical sources before confirming the diagnosis.'
)

patch(
    118,
    '**Fact:** Visual inspection via strobe confirmed one belt behaving differently ("freezing").',
    '**Observation:** Under stroboscopic illumination, one belt appeared to freeze while others moved. This observation requires physical verification because apparent motion depends on the strobe frequency.'
)

patch(
    118,
    '(though the unsteady phase makes this unlikely).',
    'The strobe observation alone cannot distinguish a physical belt fault from an apparent-motion effect.'
)

# ROW 400: remove unsupported fluid-mechanics claims
patch(
    400,
    'At this viscosity, the fluid behaves more like a semi-solid than a liquid during the initial startup phase. The internal clearances of the gear pump cannot fill fast enough because the fluid cannot flow into the expanding tooth gaps against the resistance of its own internal friction.',
    'At this viscosity, inlet flow and pump filling may be inadequate for the specified start-up conditions. The actual effect depends on the pump design, inlet pressure, fluid temperature, and the manufacturer’s viscosity limits.'
)

patch(
    400,
    'The noise generated is typically a high-pitched whine or scream caused by metal-to-metal contact as the gears attempt to shear the thick fluid without adequate lubrication film formation.',
    'Noise alone cannot distinguish viscosity-related starvation from cavitation or another mechanical problem. Confirm the pump condition and lubrication requirements using manufacturer guidance and appropriate measurements.'
)

patch(
    400,
    'Strictly temperature-dependent. Noise and flow loss will diminish rapidly as the oil warms and viscosity drops below the 290 cSt threshold.',
    'Strongly affected by temperature because oil viscosity changes with temperature. Verify the actual viscosity against the manufacturer’s permitted start-up range; do not assume that warming alone will resolve the problem.'
)

patch(
    400,
    '| **Physical Cause** | Local pressure drops below vapor pressure, creating vapor bubbles. | Fluid inertia and internal friction prevent the pump chambers from filling (inability to overcome yield stress). |',
    '| **Physical Cause** | Local pressure drops below vapor pressure, creating vapor bubbles; verify this mechanism rather than assuming it. | Flow may be reduced or absent if inlet conditions prevent adequate pump filling. Do not assume yield-stress behavior without fluid-specific evidence. |'
)

patch(
    400,
    'However, the viscosity exceeding the limit is the definitive blocker.',
    'The measured viscosity exceeds the stated start-up limit and is therefore a significant non-compliance that must be addressed before an authorized restart. The contribution of the piping configuration should also be verified.'
)

patch(
    400,
    'Verify if the pipe diameter matches the recommended intake velocity limits (typically 1.0 to 1.5 m/s).',
    'Verify pipe diameter, inlet velocity, pressure losses, fittings, and suction conditions against the pump manufacturer’s requirements and approved system design. Do not apply a generic velocity limit without checking the equipment specification.'
)

patch(
    400,
    '**Conclusion:** The primary cause is the operation of the pump outside its specified viscosity limit (350 cSt > 290 cSt), compounded by a non-compliant intake line design. The pump must not be operated until the oil is warmed to the correct viscosity and the intake piping is modified to remove restrictions.',
    '**Conclusion:** The measured viscosity (350 cSt) exceeds the stated maximum start-up viscosity (290 cSt), and the intake arrangement may add pressure losses. Keep the pump out of service until the responsible engineer has assessed the condition, confirmed the required viscosity and inlet conditions, and approved any necessary corrective work and restart under the manufacturer’s instructions and site procedures.'
)

# ROW 909: remove the remaining 100 G implication
patch(
    909,
    'At acceleration levels above 100 Gs, the collapse of vapor bubbles generates intense micro-jets and shock waves against the metal surface. This leads to:',
    'If cavitation is confirmed, repeated bubble collapse near an impeller surface can generate localized impacts that may cause material erosion over time. The extent of damage depends on the pump, operating conditions, material, and exposure. Potential consequences include:'
)

# Save only after every guarded patch succeeds.
assert len(records) == 1000
assert all(
    r.get("enhanced_prompt") and r.get("enhanced_completion")
    for r in records
)

target.write_text(
    "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
    encoding="utf-8"
)

print("V6 CREATED:", target)
print("Records:", len(records))
print("Modified rows: [118, 400, 909]")
print("Validation: PASSED")
