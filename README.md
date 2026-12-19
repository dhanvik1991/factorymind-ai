# FactoryMind AI

**AI-Powered Manufacturing Intelligence and Predictive Maintenance Assistant**

FactoryMind AI is a manufacturing-domain AI prototype developed for the HackCulture AI Engineer (Model Building) challenge. It combines manufacturing knowledge dataset creation and curation with Adaption Adaptive Data experiments and AutoScientist LoRA fine-tuning.

## Project Overview

The project explores two complementary areas:

1. **Manufacturing knowledge assistant:** instruction-based manufacturing knowledge dataset creation, curation, evaluation, and model adaptation.
2. **Predictive maintenance demonstration:** a supporting workflow based on the AI4I 2020 predictive-maintenance dataset.

The AI4I 2020 dataset is synthetic and should not be interpreted as real factory telemetry.

## Technology

- Python
- Adaption SDK
- Adaption Adaptive Data
- Adaption AutoScientist
- Qwen3.5-2B
- LoRA instruction fine-tuning
- JSONL dataset curation and validation

## Dataset

The original manufacturing knowledge dataset contains 1,000 generated instruction/completion records.

| Artifact | Purpose |
|---|---|
| `manufacturing_knowledge.jsonl` | Original generated dataset |
| `manufacturing_knowledge_raw_verified.jsonl` | Raw-verified dataset used for the second training run |
| `manufacturing_knowledge_curated_v1.jsonl` | Curated dataset used to prepare the raw training upload |
| `manufacturing_knowledge_curated_v8.jsonl` | Final post-training curated dataset |

The final V8 dataset contains 1,000 records. Its integrity audit confirmed valid JSONL, populated prompt/completion fields, no exact duplicate records, and changes limited to rows 118, 400, and 909 relative to V7.

**V8 SHA-256**

`02c80bdf2f8d0bb1f22332792654c57104d8ac84a41908944dd59cf025d4e5d9`

V8 was finalized after the training experiments. It was not used in either AutoScientist run.

## Adaption Dataset Experiments

### Generated dataset

- Dataset ID: `fe5a393c-92fa-45e3-bb6d-4ac03452944e`
- Records: 1,000

### Adaptive Data

The Adaptive Data workflow completed and returned an evaluation grade of A/A, with a reported score improvement from 9.0 to 9.4.

However, the adapted dataset export contained null enhanced-prompt fields. A recovery candidate also showed prompt/completion alignment problems. That export was therefore not used for training.

A separate raw upload with verified prompt/completion columns was used for the second AutoScientist experiment.

## AutoScientist Model Training

Both experiments used Qwen/Qwen3.5-2B with instruction fine-tuning and LoRA.

| Metric | Run 1 | Run 2 |
|---|---:|---:|
| Experiment ID | `82202369-5406-4feb-a054-bd6f5ce5367d` | `5fe00435-26a1-4b62-be87-f5f507ef5f6a` |
| Dataset | Generated dataset | Raw-verified upload |
| Status | Succeeded | Succeeded |
| Iterations | 1 | 1 |
| Reported best win rate | 23.16% | 31.25% |
| Final evaluation loss | 1.464722 | 1.446533 |
| Best accuracy | Not available | Not available |

Run 2 improved the reported win rate by 8.09 percentage points over Run 1.

**Metric clarification:** AutoScientist's reported win rate is not classification accuracy. The best-accuracy field was unavailable, so no accuracy claim is made.

## Model Artifact

The downloaded Run 2 artifact is:

`models/autoscientist/factorymind_lora_adapter_run2.tar.zst`

It is a LoRA adapter, not a complete standalone model. It requires a compatible base model and an appropriate inference environment. Local adapter inference has not been independently verified.

## Limitations and Future Work

- The reported win rates are below the 70% target.
- Win rate must not be interpreted as accuracy.
- Adaptive Data's exported enhanced-prompt fields were null, so that export was not used for training.
- V8 curation was completed after the training experiments and has not been used for another training run.
- The downloaded model is an adapter and requires a compatible base model.
- Independent inference and evaluation on held-out manufacturing questions remain future work.
- The AI4I 2020 demonstration dataset is synthetic and does not establish performance on real industrial equipment.

## Safety Disclaimer

FactoryMind AI is a prototype for research and demonstration. It is not a certified industrial control, diagnostic, or safety system. Maintenance decisions, operating limits, shutdowns, and restart authorization must follow equipment-manufacturer documentation, approved site procedures, and qualified engineering judgment.
