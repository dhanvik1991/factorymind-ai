
import json
from pathlib import Path
from datetime import datetime, timezone

from adaption import Adaption


# ============================================================
# FACTORYMIND AI - MANUFACTURING DATASET GENERATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_ROOT / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

RESPONSE_PATH = REPORT_DIR / "dataset_generation_response.json"


client = Adaption()


dataset_prompt = """
Create a high-quality instruction fine-tuning dataset for
FactoryMind AI, an AI-powered manufacturing intelligence
and predictive maintenance assistant.

TARGET USERS:
Manufacturing engineers, maintenance technicians,
production supervisors and machine operators.

GENERATE DIVERSE EXAMPLES ACROSS THESE 12 DOMAINS:

1. Predictive maintenance fundamentals.
2. Machine failure diagnosis and troubleshooting.
3. Rotational speed, torque and tool wear analysis.
4. Air temperature and process temperature monitoring.
5. Industrial sensors and condition monitoring.
6. Preventive and corrective maintenance.
7. Root cause analysis and fault investigation.
8. Manufacturing process monitoring.
9. Machine health indicators and anomaly detection.
10. Safe maintenance procedures and escalation.
11. AI-based failure prediction and model limitations.
12. Interpretation of predictive maintenance alerts.

EXAMPLE TYPES:

Include a balanced mixture of:

- Technical concept explanations.
- Realistic machine troubleshooting scenarios.
- Multi-parameter engineering reasoning.
- Step-by-step maintenance workflows.
- Abnormal operating condition investigations.
- Predictive maintenance alert interpretation.
- Questions involving incomplete information.
- Questions involving conflicting sensor readings.
- Beginner and intermediate technical questions.
- Questions about responsible use of AI in factories.

ENGINEERING SCENARIO REQUIREMENTS:

Use realistic numerical examples with correct units.

Where relevant, include:
- Air temperature [K]
- Process temperature [K]
- Rotational speed [rpm]
- Torque [Nm]
- Tool wear [min]
- Machine Type [L, M, H]

Explain how multiple parameters may interact.
Do not assume correlation proves causation.

For AI4I-related scenarios:
- The target is Machine failure (0 or 1).
- AI4I 2020 is a synthetic predictive-maintenance dataset.
- It is not real factory telemetry.
- It does not contain pressure or production-speed percentage.
- Never invent missing dataset features.

ANSWER QUALITY REQUIREMENTS:

Every completion should:
- Directly answer the question.
- Explain the engineering reasoning.
- Provide practical next steps where appropriate.
- Distinguish facts, assumptions and possibilities.
- State when more measurements or inspection are required.
- Avoid unsupported certainty.
- Avoid repetitive generic explanations.

SAFETY REQUIREMENTS:

- Never invent manufacturer operating limits.
- Never invent machine-specific pressure or temperature limits.
- Never claim an AI prediction proves a machine failure.
- Do not recommend operating outside approved specifications.
- Include isolation and lockout/tagout precautions
  when maintenance involves hazardous energy.
- Defer to manufacturer documentation and site procedures.

DATASET QUALITY:

- Generate diverse instruction-completion examples.
- Avoid duplicate prompts and near-duplicate answers.
- Avoid contradictory technical guidance.
- Vary question complexity and scenario structure.
- Prefer useful engineering explanations over short,
  generic textbook definitions.
- Do not fabricate research citations or standards.
- Do not present generated scenarios as actual factory data.

DATA FORMAT:

Each example must contain:
- prompt: A clear manufacturing-related question or scenario.
- completion: A technically useful, well-structured answer.
- context: Relevant scenario information when necessary.

The goal is to train a reliable manufacturing intelligence
assistant that can reason about machine conditions,
explain maintenance issues and support responsible
engineering decisions.
"""


def make_json_safe(value):
    """Convert SDK response values into JSON-compatible values."""

    if hasattr(value, "model_dump"):
        return value.model_dump(mode="json")

    if hasattr(value, "dict"):
        return value.dict()

    if isinstance(value, dict):
        return {
            str(key): make_json_safe(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):
        return [make_json_safe(item) for item in value]

    if isinstance(value, (str, int, float, bool)) or value is None:
        return value

    return str(value)


def main():

    print("=" * 60)
    print("FACTORYMIND AI - DATASET GENERATION")
    print("=" * 60)

    print("\nSubmitting manufacturing dataset generation request...")
    print("Requested examples: 1000")

    # This call starts the generation request.
    # Do not repeat it just to inspect the response.
    run = client.datasets.invent(
        dataset_prompt=dataset_prompt,
        rows=1000,
        name="FactoryMind Manufacturing Intelligence",
        training_type="instruction_dataset",
    )

    print("\nGENERATION RESPONSE RECEIVED")
    print("-" * 60)

    print("Response class:", type(run).__name__)

    # Inspect the actual SDK response.
    if hasattr(run, "model_dump"):
        response_data = run.model_dump(mode="json")

    elif hasattr(run, "dict"):
        response_data = run.dict()

    else:
        response_data = {
            "response": str(run),
            "available_attributes": [
                attribute
                for attribute in dir(run)
                if not attribute.startswith("_")
            ],
        }

    response_data = make_json_safe(response_data)

    print("\nActual response:")
    print(json.dumps(response_data, indent=4, default=str))

    # Save the response for subsequent status retrieval.
    saved_data = {
        "project": "FactoryMind AI",
        "dataset_name": "FactoryMind Manufacturing Intelligence",
        "requested_rows": 1000,
        "request_time_utc": datetime.now(timezone.utc).isoformat(),
        "response": response_data,
    }

    with open(RESPONSE_PATH, "w") as file:
        json.dump(saved_data, file, indent=4)

    print("\nResponse saved to:")
    print(RESPONSE_PATH)

    print("\nIMPORTANT:")
    print("Inspect the returned identifiers before making")
    print("another generation request or starting Adaptive Data.")


if __name__ == "__main__":
    main()
