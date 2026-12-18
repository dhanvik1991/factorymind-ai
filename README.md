# FactoryMind AI

AI-Powered Manufacturing Intelligence and Predictive Maintenance Assistant.

## Overview
Manufacturing-domain AI project developed for the HackCulture AI Engineer challenge.

## Technology
- Python
- Adaption SDK
- Adaptive Data
- AutoScientist
- Qwen3.5-2B
- LoRA fine-tuning

## Dataset
- Dataset ID: fe5a393c-92fa-45e3-bb6d-4ac03452944e
- Generated records: 1,000
- Original data: data/adaption/manufacturing_knowledge.jsonl

## Model Training
- Experiment ID: 82202369-5406-4feb-a054-bd6f5ce5367d
- Model: Qwen/Qwen3.5-2B
- Method: Instruction fine-tuning with LoRA
- Status: Succeeded
- Iterations: 1
- Reported win rate: 23.16% (target: 70%)
- Final evaluation loss: approximately 1.4647

## Important Limitations
The adapted dataset export contained null prompt fields. The recovery candidate also showed mismatched prompt-completion pairs. The original generated dataset was used for training.

The downloaded model is a LoRA adapter, not a complete standalone model. It requires a compatible base model.

## Future Work
- Improve dataset quality and alignment.
- Conduct independent model evaluation.
- Test adapter inference with the compatible base model.
- Build a manufacturing assistant demonstration interface.

## Disclaimer
This is a prototype. The reported metrics do not establish production readiness or suitability for safety-critical manufacturing decisions.
