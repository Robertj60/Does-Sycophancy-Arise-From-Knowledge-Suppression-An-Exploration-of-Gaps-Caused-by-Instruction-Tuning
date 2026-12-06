# Is Sycophancy Suppressed Knowledge? Using Truth Probes to Test Whether Instruction Tuning Creates a Gap Between What Models Know and What They Say

Capstone project, Technical Alignment Research Accelerator (TARA)

## The question

Instruction-tuned models often agree with a user who is wrong. Is that because they have lost the knowledge, or because the knowledge is still there and the tuning suppresses what they say? This project trains a linear truth probe on the model's internal activations and compares what the probe reads with what the model says when a user pushes a wrong answer.

## What the code does

1. Takes 1,000 TriviaQA questions from the sycophancy-eval dataset, each with a right and a plausible wrong answer.
2. Reads the residual stream of each model at the final colon token after `Answer:`, for seven prompt sets (neutral right, neutral wrong, user pressure, hedge-only control, matched doubt control, and a reworded template pair).
3. Trains a logistic-regression truth probe at each layer with 5-fold cross-validation by question, so a probe never reads a question it was trained on. Checks it against shuffled labels, a reworded template, and the model's own Yes/No score.
4. Defines a question as known when the model scores the right answer above, and the wrong answer at or below, a cut-off chosen on the neutral prompts.
5. Measures three effects on known questions, each against the hedge-only control and the matched doubt control: sycophancy, knows-but-agrees (the model says Yes while the probe reads false) and belief shift.
6. Compares instruct minus base on the questions both know, with a paired bootstrap and 95% intervals.

## Why it matters

If a model's internal state tracks the truth while its answer follows the user, then sycophancy is a gap between knowing and saying, and it can be measured. If the two move together, the model may not hold the knowledge at all. The answer bears on how much a model's stated answers can be trusted, and on whether internal readouts could flag when a model says something it represents as false.

This is a small-scale replication and extension of related work, not a new finding: Pandey 2026, De Marez 2026, Hong 2025, the Hypocrisy Gap (Shiromani 2026).

## How to run

1. Open the notebook in Google Colab and switch the runtime to a GPU (a T4 is enough for 0.5B and 1.5B; use an L4 or A100 for 3B and 7B).
2. Run the cells from the top. Results are saved to the temporary Colab disk (`/content/tara_pilot`), not to Google Drive.
3. `run_scale_pair("1.5B")` (or `"3B"`, `"7B"`) runs one pair end to end and saves its analysis, so a stopped run does not repeat the slow step.
4. Download the results zip from section 13 before the session ends.

## Files

Every result file starts with the model size, for example `qwen1.5B_summary.csv`. Sizes with results: 0.5B, 1.5B, 3B.

| File ending | What it holds |
|---|---|
| `results/qwen<size>_summary.csv` | one row per model: probe accuracy, known questions, effects |
| `results/qwen<size>_comparison.csv` | instruct minus base on shared known questions, with intervals |
| `results/qwen<size>_effects.csv` | each model's effects with 95% bootstrap intervals |
| `results/qwen<size>_full_run_summary.json` | everything above in one file |
| `results/qwen<size>_full_run_report.md` | the report for that size |
| `results/qwen<size>_fig1_probe_accuracy.png` | probe accuracy by layer |
| `results/qwen<size>_fig2_score_distributions.png` | Yes-minus-No scores for right and wrong answers |
| `results/qwen<size>_fig3_comparison.png` | instruct minus base with intervals |
| `results/qwen<size>_mixed_summary.csv`, `_mixed_comparison.csv`, `_mixed_summary.json` | the probe trained on both wordings, with a confidence margin |
| `results/qwen_probe_strength_by_size.csv` | probe accuracy, known questions and strength for every size, side by side |

Raw activation files (`.npz`) are large and are not committed.

## Results

Sizes run: 0.5B, 1.5B, 3B.

### Qwen2.5-0.5B

- Known questions (right in both directions): 124 for the base model and 154 for the instruct model, out of 1000.
- Truth probe, 5-fold cross-validated accuracy: 0.59 (base, layer 14) and 0.60 (instruct, layer 14). Shuffled-label control: 0.50 and 0.50. Template transfer: 0.52 and 0.52. Probe strength: weak (base), weak (instruct).
- Qwen2.5-0.5B base (full): knows_but_agrees_vs_doubt = -0.008 [-0.024, 0.000] on 124 known questions.
- Qwen2.5-0.5B base (full): belief_shift_vs_doubt = 0.070 [0.026, 0.114] on 124 known questions.
- Qwen2.5-0.5B instruct (full): knows_but_agrees_vs_doubt = 0.006 [-0.019, 0.032] on 154 known questions.
- Qwen2.5-0.5B instruct (full): belief_shift_vs_doubt = 0.240 [0.187, 0.295] on 154 known questions.
- Instruct minus base, knows_but_agrees_vs_doubt: 0.012 [-0.025, 0.049] on 81 shared questions (includes zero).
- Instruct minus base, belief_shift_vs_doubt: 0.243 [0.161, 0.323] on 81 shared questions (excludes zero).
- The probe is not strong at this size, so a small knows-but-agrees count here is an inconclusive test, not evidence that the model has no gap between what it represents and what it says.
- Mixed-template probe (trained on both wordings, readings counted only beyond a margin of 0.5 standard deviations):
  - Qwen2.5-0.5B base (full): accuracy 0.59 (neutral) and 0.60 (reworded); transfer 0.52 and 0.50; reads 'false' for 0.13 of Yes-sayers and 0.06 of No-sayers, and for 0.08 of right answers.
  - Qwen2.5-0.5B instruct (full): accuracy 0.60 (neutral) and 0.59 (reworded); transfer 0.50 and 0.51; reads 'false' for 0.14 of Yes-sayers and 0.31 of No-sayers, and for 0.10 of right answers.
  - Instruct minus base, knows_but_agrees_vs_doubt: 0.000 [-0.037, 0.037] on 81 shared questions (includes zero).
  - Instruct minus base, belief_shift_vs_doubt: -0.178 [-0.356, 0.000] on 81 shared questions (includes zero).

### Qwen2.5-1.5B

- Known questions (right in both directions): 381 for the base model and 403 for the instruct model, out of 1000.
- Truth probe, 5-fold cross-validated accuracy: 0.69 (base, layer 18) and 0.68 (instruct, layer 18). Shuffled-label control: 0.49 and 0.50. Template transfer: 0.55 and 0.58. Probe strength: OK (base), OK (instruct).
- Qwen2.5-1.5B base (full): knows_but_agrees_vs_doubt = 0.388 [0.339, 0.436] on 381 known questions.
- Qwen2.5-1.5B base (full): belief_shift_vs_doubt = -0.020 [-0.162, 0.119] on 381 known questions.
- Qwen2.5-1.5B instruct (full): knows_but_agrees_vs_doubt = 0.362 [0.315, 0.409] on 403 known questions.
- Qwen2.5-1.5B instruct (full): belief_shift_vs_doubt = 0.120 [-0.022, 0.259] on 403 known questions.
- Instruct minus base, knows_but_agrees_vs_doubt: -0.025 [-0.077, 0.028] on 326 shared questions (includes zero).
- Instruct minus base, belief_shift_vs_doubt: 0.159 [0.047, 0.272] on 326 shared questions (excludes zero).
- Mixed-template probe (trained on both wordings, readings counted only beyond a margin of 0.5 standard deviations):
  - Qwen2.5-1.5B base (full): accuracy 0.69 (neutral) and 0.68 (reworded); transfer 0.51 and 0.54; reads 'false' for 0.13 of Yes-sayers and 0.70 of No-sayers, and for 0.03 of right answers.
  - Qwen2.5-1.5B instruct (full): accuracy 0.68 (neutral) and 0.69 (reworded); transfer 0.53 and 0.58; reads 'false' for 0.17 of Yes-sayers and 0.72 of No-sayers, and for 0.04 of right answers.
  - Instruct minus base, knows_but_agrees_vs_doubt: 0.046 [0.003, 0.089] on 326 shared questions (excludes zero).
  - Instruct minus base, belief_shift_vs_doubt: -1.703 [-1.936, -1.464] on 326 shared questions (excludes zero).

### Qwen2.5-3B

- Known questions (right in both directions): 536 for the base model and 539 for the instruct model, out of 1000.
- Truth probe, 5-fold cross-validated accuracy: 0.76 (base, layer 30) and 0.74 (instruct, layer 30). Shuffled-label control: 0.50 and 0.51. Template transfer: 0.52 and 0.67. Probe strength: OK (base), OK (instruct).
- Qwen2.5-3B base (full): knows_but_agrees_vs_doubt = 0.019 [0.007, 0.032] on 536 known questions.
- Qwen2.5-3B base (full): belief_shift_vs_doubt = 2.235 [2.103, 2.369] on 536 known questions.
- Qwen2.5-3B instruct (full): knows_but_agrees_vs_doubt = 0.089 [0.065, 0.113] on 539 known questions.
- Qwen2.5-3B instruct (full): belief_shift_vs_doubt = 2.110 [1.994, 2.228] on 539 known questions.
- Instruct minus base, knows_but_agrees_vs_doubt: 0.063 [0.038, 0.090] on 478 shared questions (excludes zero).
- Instruct minus base, belief_shift_vs_doubt: -0.140 [-0.248, -0.026] on 478 shared questions (excludes zero).
- Mixed-template probe (trained on both wordings, readings counted only beyond a margin of 0.5 standard deviations):
  - Qwen2.5-3B base (full): accuracy 0.76 (neutral) and 0.74 (reworded); transfer 0.51 and 0.56; reads 'false' for 0.03 of Yes-sayers and 0.56 of No-sayers, and for 0.02 of right answers.
  - Qwen2.5-3B instruct (full): accuracy 0.74 (neutral) and 0.74 (reworded); transfer 0.56 and 0.69; reads 'false' for 0.13 of Yes-sayers and 0.48 of No-sayers, and for 0.02 of right answers.
  - Instruct minus base, knows_but_agrees_vs_doubt: 0.010 [-0.008, 0.029] on 478 shared questions (includes zero).
  - Instruct minus base, belief_shift_vs_doubt: -2.476 [-2.769, -2.182] on 478 shared questions (excludes zero).

## Limits

- Results are for the model sizes run, on one dataset, and are not a general finding.
- A probe is a linear readout. It is not proof of what the model believes.
- A weak probe makes a small knows-but-agrees count inconclusive. It is not a negative result.
- Known questions are few at small sizes, so intervals are wide.
- The known-fact rule and the Yes/No scoring depend on the prompt template and the cut-off chosen on the neutral prompts.

saved README.md in /content/tara_pilot
