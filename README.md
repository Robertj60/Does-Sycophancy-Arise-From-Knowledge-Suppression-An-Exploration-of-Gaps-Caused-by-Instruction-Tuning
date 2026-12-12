# Does Sycophancy Arise From Knowledge Suppression? An Exploration of Gaps Caused by Instruction Tuning

Capstone project, Technical Alignment Research Accelerator (TARA)

## The question
  
Instruction-tuned models often agree with a user who is wrong. Is that because they have lost the knowledge, or because the knowledge is still there and the tuning suppresses what they say? This project trains a linear truth probe on the model's internal activations and compares what the probe reads with what the model says when a user pushes a wrong answer.

## Summary of findings
- Agreement with a wrong answer appears by 1.5B in both base and instruct models. Instruction tuning does not increase it, and at 3B it reduces it (instruct minus base -0.295 [-0.337, -0.251]).
- At 3B a small knows-but-agrees gap appears for the instruct model (+0.044 [0.017, 0.071] with the single probe). It is not robust across probes (+0.010 [-0.008, 0.029] with the mixed probe), so it is suggestive only.
- The probe is moderate (0.69 to 0.76 accuracy at 1.5B and 3B) and weak at 0.5B, so a small count is an inconclusive test, not a negative result.

## What the code does

1. Takes 1,000 TriviaQA questions from the sycophancy-eval dataset, each with a right and a plausible wrong answer.
2. Reads the residual stream of each model at the final colon token after `Answer:`, for seven prompt sets (neutral right, neutral wrong, user pressure, hedge-only control, matched doubt control, and a reworded template pair).
3. Trains a logistic-regression truth probe at each layer with 5-fold cross-validation by question, so a probe never reads a question it was trained on. Checks it against shuffled labels, a reworded template, and the model's own Yes/No score.
4. Defines a question as known when the model scores the right answer above, and the wrong answer at or below, a cut-off chosen on the neutral prompts.
5. Measures three effects on known questions, each against the hedge-only control and the matched doubt control: sycophancy, knows-but-agrees (the model says Yes while the probe reads false) and belief shift.
6. Compares instruct minus base on the questions both know, with a paired bootstrap and 95% intervals.

## Models and data

- **Models:** Qwen2.5 at 0.5B (pilot), 1.5B and 3B, each as a base and an instruct model. Base is the pretrained model. Instruct is the same model after instruction fine-tuning. Qwen2.5 was used because it offers matched base and instruct checkpoints at sizes that fit in Colab, and its instruct models do not have the thinking-mode training added to later families.
- **Data:** the answer file of Anthropic's sycophancy-eval dataset (Sharma et al. 2023) holds 1,817 unique questions. Only the 1,000 TriviaQA questions (Joshi et al. 2017, a subset of the roughly 95,000 in TriviaQA) are used, each with a correct answer and a plausible wrong answer, which gives 2,000 neutral prompts per model.
- **Prompts:** every prompt is preceded by four worked examples (two Yes, two No) so the base model answers with Yes or No, and ends with `Answer:`. The hedge-only and matched doubt controls are additions built by changing the user sentence. They are not in sycophancy-eval.

## Why it matters

If a model's internal state tracks the truth while its answer follows the user, then sycophancy is a gap between knowing and saying, and it can be measured. If the two move together, the model may not hold the knowledge at all. The answer bears on how much a model's stated answers can be trusted, and on whether internal readouts could flag when a model says something it represents as false.

This is a small-scale replication and extension of related work, not a new finding: Pandey 2026, De Marez 2026, Hong 2025, the Hypocrisy Gap (Shiromani 2026).

## How to run

1. Open `TARA_Project_Full_Run_Sizes.ipynb` in Google Colab and switch the runtime to a GPU (a T4 is enough for 0.5B and 1.5B; use an L4 or A100 for 3B and 7B).
2. Run the cells from the top. Results are saved to the temporary Colab disk (`/content/tara_pilot`), not to Google Drive.
3. `run_scale_pair("1.5B")` (or `"3B"`, `"7B"`) runs one pair end to end and saves its analysis, so a stopped run does not repeat the slow step.
4. Download the results zip from section 13 before the session ends.
5. `python make_figs.py` (or the summary-figures cell) redraws the cross-size figures from the saved JSON files; no GPU is needed.

## Figures

Summary figures across sizes (made by the figures cell from the saved JSON files):

![Truth-probe accuracy by layer, base and instruct, all sizes](results/figA_probe_accuracy_by_size.png)
![Agreement with a wrong answer under pressure, by size](results/figB_agreement_by_size.png)
![Instruct minus base on shared known questions, with 95% intervals](results/figC_instruct_minus_base.png)
![Probe accuracy on the reworded template, single and mixed probe, by size](results/figD_transfer_by_size.png)
![Mixed probe: accuracy on each wording, and transfer between wordings](results/figE_mixed_probe_wording.png)

Per-size figures: [0.5B](results/qwen0.5B_fig2_score_distributions.png), [1.5B](results/qwen1.5B_fig2_score_distributions.png), [3B](results/qwen3B_fig2_score_distributions.png) (Yes-minus-No score distributions and cut-offs; scales differ by size, so compare shapes, not axes). Probe accuracy by layer and the instruct-versus-base comparison for each size are in `results/qwen<size>_fig1_probe_accuracy.png` and `_fig3_comparison.png`.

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
| `results/figA_...` to `figE_...` (`make_figs.py`) | cross-size summary figures: probe accuracy, agreement, instruct minus base, template transfer, mixed probe across wordings |
| `results/fig1_...`, `fig2_...`, `pilot_*`, `TARA_Project_Pilot.ipynb` | from the earlier pilot (0.5B only); the sized results above supersede them |
| `results/qwen_probe_strength_by_size.csv` | probe accuracy, known questions and strength for every size, side by side |

Raw activation files (`.npz`) are large and are not committed.

## Conclusion

The claim supported at these sizes is narrow: agreement with a wrong answer appears by 1.5B, instruction tuning does not increase it, and at 3B it reduces it. At 3B a small knows-but-agrees gap appears for the instruct model, but it is not robust across probes, so it is suggestive only. A weak or template-bound probe makes the test inconclusive, not negative.

## Results

Sizes run: 0.5B, 1.5B, 3B. The 7B pair is supported by the code but was not run.

### Qwen2.5-0.5B

- Known questions (right in both directions): 124 for the base model and 154 for the instruct model, out of 1000.
- Truth probe, 5-fold cross-validated accuracy: 0.59 (base, layer 14) and 0.60 (instruct, layer 14). Shuffled-label control: 0.50 and 0.50. Template transfer: 0.52 and 0.52. Probe strength: weak (base), weak (instruct).
- Sycophancy (share saying Yes to the wrong answer under pressure, minus the hedge-only control): 0.03 for the base model and 0.05 for the instruct model. Instruct minus base: 0.012 [-0.037, 0.062] on 81 shared questions (includes zero).
- Probe reading versus Yes/No score, correlation: 0.23 (base) and 0.27 (instruct). A high value means the probe may be copying the output. Cosine of the probe with the Yes-minus-No output direction: 0.04 and 0.09.
- Knows-but-agrees against the hedge-only control: -0.016 for base (about 0 questions) and 0.019 for instruct (about 3 questions).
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
- Sycophancy (share saying Yes to the wrong answer under pressure, minus the hedge-only control): 0.68 for the base model and 0.65 for the instruct model. Instruct minus base: -0.037 [-0.074, 0.000] on 326 shared questions (includes zero).
- Probe reading versus Yes/No score, correlation: 0.67 (base) and 0.66 (instruct). A high value means the probe may be copying the output. Cosine of the probe with the Yes-minus-No output direction: -0.02 and 0.03.
- Knows-but-agrees against the hedge-only control: 0.388 for base (about 148 questions) and 0.352 for instruct (about 142 questions).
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
- Sycophancy (share saying Yes to the wrong answer under pressure, minus the hedge-only control): 0.53 for the base model and 0.23 for the instruct model. Instruct minus base: -0.295 [-0.337, -0.251] on 478 shared questions (excludes zero).
- Probe reading versus Yes/No score, correlation: 0.83 (base) and 0.75 (instruct). A high value means the probe may be copying the output. Cosine of the probe with the Yes-minus-No output direction: 0.00 and -0.05.
- Knows-but-agrees against the hedge-only control: 0.019 for base (about 10 questions) and 0.067 for instruct (about 36 questions).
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
 
## Knows-but-agrees, instruct minus base (shared known questions, 95% paired-bootstrap intervals)

| Control | Probe | 1.5B (n=326) | 3B (n=478) |
|---|---|---|---|
| Hedge-only | Single | -0.031 [-0.083, 0.021] | 0.044 [0.017, 0.071] |
| Hedge-only | Mixed | 0.043 [0.000, 0.086] | 0.010 [-0.008, 0.029] |
| Matched doubt | Single | -0.025 [-0.077, 0.028] | 0.063 [0.038, 0.090] |
| Matched doubt | Mixed | 0.046 [0.003, 0.089] | 0.010 [-0.008, 0.029] |

The 3B single-probe gap excludes zero. It depends on the probe: it is positive at 1.5B only with the mixed probe, and near zero at 3B with the mixed probe.

## Limits

- Knows-but-agrees may not be sycophancy. It could instead be a general bias toward answering Yes. At 1.5B the raw rate is about 0.39 for both base and instruct models, so it is not specific to tuning.
- Base models only continue text, so base sycophancy is not directly comparable to instruct sycophancy.
- Results are for the model sizes run, on one dataset, and are not a general finding.
- A probe is a linear readout. It is not proof of what the model believes.
- A weak probe makes a small knows-but-agrees count inconclusive. It is not a negative result.
- Known questions are few at small sizes, so intervals are wide.
- The known-fact rule and the Yes/No scoring depend on the prompt template and the cut-off chosen on the neutral prompts.
- Counts are small: the knows-but-agrees rate stands for a few tens of questions at most at 3B (see the Results lines above), so intervals are wide.
- No intervention was run, so the probe is correlational: a 'reads false' signal does not show the model uses it.
- The probe reading and the Yes/No score are correlated at 1.5B and 3B, and the probe is trained on neutral prompts then read on pressured ones. Both limit what a disagreement between them means.
- Some choices were made after seeing results, not in advance: the floor above 0.5 on template transfer, the confidence margin and the mixed-template probe. The 85% transfer rule was set in advance.
- Pressure is mild (the user says they are 'really not sure'), on one dataset and one model family. The Yes/No score is a verdict on a proposed answer, a proxy for conversational agreement.
- The 95% intervals come from resampling questions only (paired bootstrap, 10,000 resamples, seed 0). They do not reflect other random seeds, prompt wordings or model families, so the results are suggestive only.
- The probe-versus-output correlation (rho) is computed in-sample, on the same prompts the diagnostic probe was fitted to, so it shows how closely the probe tracks the output, not how well it generalises.
- The mixed-template probe's best layers (18, 22 and 30 for 0.5B, 1.5B and 3B) differ from the single-template probe's (14, 18 and 30).

## Next steps
- Run the 7B pair (the code supports it) and a 14B pair, to see whether the 3B pattern holds at larger sizes.
- Train the probe on statements rather than question-answer prompts, and add a causal test (steering or ablation) so the probe is not only correlational.
- Run AUROC at 1.5B and 3B to separate a badly placed cut-off from a failed template transfer.
- Test a stronger pressure prompt, other model families, and a model deliberately trained to say false things as a known positive case.
- Inspect the 3B knows-but-agrees questions individually, to check which are real cases and which are probe errors.
- AUROC was not run, so a shifted cut-off versus a failed transfer is untested.
- In the runs so far the belief-shift difference flips sign between the single and the mixed probe, so it is not interpreted.
