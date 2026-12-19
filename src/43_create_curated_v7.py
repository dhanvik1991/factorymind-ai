import json
from pathlib import Path

SOURCE = Path("data/adaption/manufacturing_knowledge_curated_v6.jsonl")
TARGET = Path("data/adaption/manufacturing_knowledge_curated_v7.jsonl")

if TARGET.exists():
    raise SystemExit("SAFETY STOP: V7 already exists. No file overwritten.")

records = [
    json.loads(line)
    for line in SOURCE.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

if len(records) != 1000:
    raise SystemExit(f"Expected 1000 records; found {len(records)}")

patches = {
    118: [
        (
            "The interaction between the multiple harmonic frequencies (1× through 4× belt RPM) in this scenario results from the non-linear dynamics of a damaged belt moving over sheaves:",
            "Harmonics at multiples of belt speed can arise from several periodic or non-linear sources. The available observations do not establish that a damaged belt is the source:"
        ),
        (
            'A healthy belt tension system typically suppresses higher-order harmonics. However, when a belt is damaged, loose, or mismatched in length/tension, the system loses linearity. The "freezing" observation suggests the damaged belt is slipping or snapping back violently, creating an impact force. These impacts are not pure sine waves; they are sharp transients. In vibration analysis, sharp transients in the time domain manifest as a series of harmonics in the frequency domain.',
            'Belt damage, incorrect tension, sheave condition, alignment, and other mechanical or measurement factors can contribute to harmonic content. The apparent freezing under stroboscopic illumination is not proof of belt slip or impact; verify the observation with the machine safely isolated and inspected.'
        ),
        (
            "The erratic phase reading confirms that the vibration vector is not stable. This occurs because the damaged belt is likely fluttering or slipping inconsistently, causing the force vector to change magnitude and direction randomly with each rotation. This distinguishes the fault from rigid mechanical issues like misalignment, which typically present with stable phase relationships.",
            "The unsteady phase indicates that the measured vibration phase is not stable under the measurement conditions. Possible explanations include changing operating conditions, measurement repeatability, looseness, belt behavior, or other mechanical sources. It does not by itself identify a belt fault or exclude misalignment."
        ),
        (
            "Replace the entire set of drive belts, not just the damaged one. Mixing old and new belts in a multi-belt drive causes uneven load distribution, leading to rapid failure of the new belt.",
            "If inspection confirms belt damage, determine the replacement scope using the drive manufacturer's instructions. Where matched sets are specified, replace the set with the correct matched belts and follow the specified tensioning procedure."
        ),
        (
            "Ensure the 1×–4× belt RPM peaks have diminished and the overall vibration at position 'B' returns to historical norms (<0.1 in/sec is often a target for healthy pumps, but defer to your specific site limits).",
            "Compare post-repair measurements with the machine's established baseline and the applicable manufacturer and site acceptance limits. Do not treat a generic vibration value as a universal acceptance criterion."
        ),
        (
            '**Assumption:** The "freezing" effect is due to a physical defect or tension loss, not a stroboscopic illusion caused by a frequency match with a healthy belt The strobe observation alone cannot distinguish a physical belt fault from an apparent-motion effect.',
            '**Limitation:** The apparent freezing effect may result from the strobe frequency and does not establish a physical belt defect. Verify belt condition through an appropriate inspection.'
        ),
        (
            "While the diagnosis is strong, a physical inspection is mandatory to confirm the root cause",
            "A physical inspection is needed to confirm the root cause"
        ),
        (
            "though the specific harmonic pattern strongly favors a mechanical belt fault.",
            "The harmonic pattern alone does not establish a mechanical belt fault."
        ),
    ],
    400: [
        (
            "The reported symptoms of loud noise and zero flow indicate a severe intake restriction preventing the pump from priming. Based on the provided parameters, the failure is likely caused by a combination of excessive fluid viscosity at cold start and intake piping geometry that creates excessive pressure drop.",
            "The reported loud noise and zero flow indicate a serious pump or system problem requiring investigation before restart. The measured cold-oil viscosity exceeds the stated start-up limit, and the intake arrangement may contribute to inlet pressure losses. The available information does not establish the precise failure mechanism."
        ),
        (
            "**1. Excessive Oil Viscosity (Primary Factor)**",
            "**1. Excessive Oil Viscosity (Potential Contributor)**"
        ),
        (
            'This creates a vacuum condition at the inlet that the fluid cannot bridge, leading to "dry running" or severe starvation.',
            "If the inlet conditions prevent adequate pump filling, starvation may occur. Confirm this using suitable pressure, flow, temperature, and equipment-condition checks rather than inferring it from noise alone."
        ),
        (
            "Hydraulic best practices dictate that intake lines should be as short and direct as possible, avoiding sudden elbows, reductions, or throttling. Each 90-degree elbow adds equivalent length to the pipe run, increasing friction loss. The reduction in cross-section acts as a throttle, significantly increasing fluid velocity locally and dropping static pressure.",
            "Elbows and changes in pipe diameter can contribute to inlet pressure losses. Their actual significance depends on flow, fluid properties, pipe dimensions, fittings, and pump operating conditions. Assess the complete suction arrangement against the approved design and manufacturer requirements."
        ),
        (
            "The pressure drop ($\\Delta P$) across the intake line is directly proportional to viscosity.",
            "The pressure loss across the intake line depends on viscosity, flow regime, geometry, fittings, and operating conditions; it should not be assumed to be directly proportional to viscosity in every case."
        ),
        (
            '| **Noise Character** | Distinctive "cracking" or "popping" sound (like gravel circulating) caused by vapor bubble collapse. | High-pitched continuous whine, scream, or groan caused by mechanical strain and shearing of thick fluid. |',
            "| **Noise Character** | Noise may vary; sound alone cannot reliably establish cavitation. | Noise may vary; sound alone cannot reliably establish viscosity-related starvation. |"
        ),
        (
            "| **Flow Behavior** | Flow may be intermittent or reduced but not necessarily zero unless the restriction is total. | Flow is often zero at startup because the fluid physically cannot enter the pump chambers fast enough. |",
            "| **Flow Behavior** | Reduced or unstable flow is possible, depending on the system and severity. | Reduced or absent flow is possible if inlet conditions prevent adequate pump filling. Neither pattern is diagnostic on its own. |"
        ),
        (
            "The oil must be heated until the viscosity drops below 290 cSt. Refer to the oil manufacturer's viscosity-temperature curve. Do not assume a universal reservoir temperature. Determine the required temperature from the actual oil manufacturer's viscosity-temperature data and the pump manufacturer's start-up requirements. Use only an approved oil-heating or conditioning method, with suitable temperature controls and safeguards.",
            "Confirm the permitted start-up viscosity and temperature using the pump and oil manufacturers' documentation. If conditioning is required, have the responsible engineer specify an approved method, temperature, controls, and safeguards. Do not heat the oil or restart based on an assumed temperature."
        ),
        (
            "A reduction in the intake line is a design flaw. Verify pipe diameter, inlet velocity, pressure losses, fittings, and suction conditions against the pump manufacturer’s requirements and approved system design. Do not apply a generic velocity limit without checking the equipment specification.",
            "Assess whether the diameter reduction is acceptable by checking pipe dimensions, inlet velocity, pressure losses, fittings, and suction conditions against the pump manufacturer's requirements and approved system design."
        ),
        (
            "Plan to replace the reduced section with a pipe of equal or larger diameter than the pump port and minimize elbows.",
            "If the assessment identifies an unacceptable restriction, have the responsible engineer specify any piping modification in accordance with the approved system design and manufacturer requirements."
        ),
        (
            "If the pump design allows, fill the pump casing with pre-warmed oil through the drain or case port before starting. This ensures immediate lubrication upon rotation.",
            "Prime or fill the pump casing only if required by the pump design, and only by following the manufacturer's specified procedure. Do not use an unapproved port or method."
        ),
    ],
    909: [
        (
            "**Diagnosis: Cavitation**",
            "**Diagnosis: Possible Cavitation**"
        ),
        (
            "Rolling element bearing defects generate vibration at specific, calculated defect frequencies (based on geometry and speed). These result in acceleration pulses that are consistently spaced and repetitive. In contrast, cavitation involves the random formation and collapse of vapor bubbles. The reported \"random\" nature of the noise and the lack of consistent periodicity in the 10 kHz to 20 kHz range align with the stochastic collapse of cavitation bubbles, which occurs on the order of 10 to 100 microseconds.",
            "Rolling-element bearing defects may produce vibration components near calculated defect frequencies, with patterns influenced by speed, load, geometry, and signal processing. Cavitation can produce broadband or irregular high-frequency activity. These are diagnostic tendencies, not definitive rules; evaluate the measured waveform and spectrum in context. The reported frequency range alone does not establish either mechanism."
        ),
        (
            "**Safe Operational Adjustments**\nBefore scheduling a shutdown, attempt to move the pump operation closer to its Best Efficiency Point (BEP) to reduce hydraulic instability. **Do not operate outside approved manufacturer specifications.**",
            "**Operating Assessment**\nDo not make operating adjustments simply to test the cavitation hypothesis. First assess the condition against manufacturer operating limits and site alarm and trip criteria. Any change to the operating point must be authorized by the responsible personnel and remain within the approved operating envelope."
        ),
    ],
}

changed = []

for row_number, replacements in patches.items():
    index = row_number - 1
    text = records[index]["enhanced_completion"]

    for old, new in replacements:
        count = text.count(old)
        if count != 1:
            raise SystemExit(
                f"SAFETY STOP: Row {row_number}: expected one exact match, found {count}:\n{old[:180]}"
            )
        text = text.replace(old, new, 1)

    records[index]["enhanced_completion"] = text
    changed.append(row_number)

with TARGET.open("w", encoding="utf-8") as f:
    for record in records:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

# Verify record count, JSON integrity, and unchanged prompts.
check = [
    json.loads(line)
    for line in TARGET.read_text(encoding="utf-8").splitlines()
    if line.strip()
]

assert len(check) == 1000
for i, (before, after) in enumerate(zip(
    [json.loads(line) for line in SOURCE.read_text(encoding="utf-8").splitlines() if line.strip()],
    check
), start=1):
    if i not in changed:
        assert before == after, f"Unexpected change in row {i}"
    else:
        assert before["enhanced_prompt"] == after["enhanced_prompt"]

print("V7 CREATED:", TARGET)
print("Records:", len(check))
print("Modified rows:", changed)
print("All other records unchanged.")
print("Validation: PASSED")
