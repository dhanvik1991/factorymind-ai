# FactoryMind AI — AutoScientist Experiment Comparison

## Experiment 1

- Experiment ID: 82202369-5406-4feb-a054-bd6f5ce5367d
- Dataset ID: fe5a393c-92fa-45e3-bb6d-4ac03452944e
- Model: Qwen/Qwen3.5-2B
- Training method: Instruction / LoRA
- Dataset rows: 1,000
- Column mapping: Platform-resolved
- Iterations: 1
- Win rate: 23.16%
- Evaluation loss: 1.46472
- Status: Succeeded

## Experiment 2

- Experiment ID: 5fe00435-26a1-4b62-be87-f5f507ef5f6a
- Dataset ID: eb1a7db5-0b7a-4de6-b629-d2de9034904d
- Model: Qwen/Qwen3.5-2B
- Training method: Instruction / LoRA
- Dataset rows: 1,000
- Prompt column: original_prompt
- Completion column: original_completion
- Iterations: 1
- Win rate: 31.25%
- Evaluation loss: 1.44653
- Status: Succeeded

## Comparison

- Win-rate improvement: 8.09 percentage points
- Relative win-rate improvement: approximately 34.97%
- Evaluation-loss reduction: approximately 1.24%
- Both runs completed without reported errors.
- Both runs had zero NaN loss batches.
- Both runs used LoRA rank 16 and alpha 32.

## Limitations

- Neither run reached its 70% target win rate.
- Accuracy was not reported.
- Evaluation loss and AutoScientist win rate are different metrics.
- These results do not establish performance on real factory equipment.
- The downloaded artifacts are LoRA adapters and require their compatible base model.
