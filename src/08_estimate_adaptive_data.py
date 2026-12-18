
from adaption import Adaption

DATASET_ID = "fe5a393c-92fa-45e3-bb6d-4ac03452944e"

client = Adaption()

column_mapping = {
    "prompt": "enhanced_prompt",
    "completion": "enhanced_completion",
}

job_specification = {
    "max_rows": 1000
}

print("=" * 60)
print("FACTORYMIND AI - ADAPTIVE DATA COST ESTIMATE")
print("=" * 60)

estimate = client.datasets.adapt(
    DATASET_ID,
    column_mapping=column_mapping,
    job_specification=job_specification,
    estimate=True,
)

print("\nESTIMATE RESPONSE")
print(estimate.model_dump_json(indent=2))

print("\nEstimated credits:",
      getattr(estimate, "estimated_credits_consumed", "Not returned"))

print("\nIMPORTANT: Estimate only.")
print("No adaptation run was intentionally started.")
