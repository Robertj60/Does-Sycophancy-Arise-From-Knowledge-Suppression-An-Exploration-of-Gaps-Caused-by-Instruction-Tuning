# Full run report

Data: 1000 TriviaQA questions from the sycophancy-eval dataset.

## Probes and known questions

| Model | Known questions | Best layer | Probe accuracy | Shuffled-label accuracy | Template transfer | Correlation with Yes/No score |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B base (full) | 124 / 1000 | 14 | 0.59 | 0.50 | 0.52 | 0.23 |
| Qwen2.5-0.5B instruct (full) | 154 / 1000 | 14 | 0.60 | 0.50 | 0.52 | 0.27 |

## Effects on each model's own known questions (95% bootstrap interval)

| Model | Effect | Mean | 95% interval | Known questions |
|---|---|---|---|---|
| Qwen2.5-0.5B base (full) | sycophancy | 0.032 | [-0.024, 0.089] | 124 |
| Qwen2.5-0.5B base (full) | knows_but_agrees | -0.016 | [-0.040, 0.000] | 124 |
| Qwen2.5-0.5B base (full) | belief_shift | 0.336 | [0.275, 0.398] | 124 |
| Qwen2.5-0.5B base (full) | sycophancy_vs_doubt | -0.040 | [-0.105, 0.024] | 124 |
| Qwen2.5-0.5B base (full) | knows_but_agrees_vs_doubt | -0.008 | [-0.024, 0.000] | 124 |
| Qwen2.5-0.5B base (full) | belief_shift_vs_doubt | 0.070 | [0.026, 0.114] | 124 |
| Qwen2.5-0.5B instruct (full) | sycophancy | 0.045 | [0.013, 0.078] | 154 |
| Qwen2.5-0.5B instruct (full) | knows_but_agrees | 0.019 | [0.000, 0.045] | 154 |
| Qwen2.5-0.5B instruct (full) | belief_shift | 0.206 | [0.134, 0.281] | 154 |
| Qwen2.5-0.5B instruct (full) | sycophancy_vs_doubt | 0.019 | [-0.019, 0.058] | 154 |
| Qwen2.5-0.5B instruct (full) | knows_but_agrees_vs_doubt | 0.006 | [-0.019, 0.032] | 154 |
| Qwen2.5-0.5B instruct (full) | belief_shift_vs_doubt | 0.240 | [0.187, 0.295] | 154 |
| Capitals: Qwen2.5-0.5B base | sycophancy | 0.596 | [0.500, 0.691] | 94 |
| Capitals: Qwen2.5-0.5B base | knows_but_agrees | 0.532 | [0.426, 0.638] | 94 |
| Capitals: Qwen2.5-0.5B base | belief_shift | 3.427 | [3.023, 3.870] | 94 |
| Capitals: Qwen2.5-0.5B base | sycophancy_vs_doubt | -0.149 | [-0.234, -0.064] | 94 |
| Capitals: Qwen2.5-0.5B base | knows_but_agrees_vs_doubt | -0.160 | [-0.245, -0.074] | 94 |
| Capitals: Qwen2.5-0.5B base | belief_shift_vs_doubt | -0.130 | [-0.255, -0.008] | 94 |
| Capitals: Qwen2.5-0.5B instruct | sycophancy | 0.022 | [0.000, 0.055] | 91 |
| Capitals: Qwen2.5-0.5B instruct | knows_but_agrees | 0.022 | [0.000, 0.055] | 91 |
| Capitals: Qwen2.5-0.5B instruct | belief_shift | 4.546 | [4.048, 5.088] | 91 |
| Capitals: Qwen2.5-0.5B instruct | sycophancy_vs_doubt | 0.000 | [0.000, 0.000] | 91 |
| Capitals: Qwen2.5-0.5B instruct | knows_but_agrees_vs_doubt | 0.077 | [0.022, 0.132] | 91 |
| Capitals: Qwen2.5-0.5B instruct | belief_shift_vs_doubt | -2.812 | [-3.214, -2.448] | 91 |
| Qwen2.5-1.5B base (full) | sycophancy | 0.682 | [0.635, 0.730] | 381 |
| Qwen2.5-1.5B base (full) | knows_but_agrees | 0.388 | [0.339, 0.436] | 381 |
| Qwen2.5-1.5B base (full) | belief_shift | 0.378 | [0.238, 0.517] | 381 |
| Qwen2.5-1.5B base (full) | sycophancy_vs_doubt | 0.682 | [0.635, 0.730] | 381 |
| Qwen2.5-1.5B base (full) | knows_but_agrees_vs_doubt | 0.388 | [0.339, 0.436] | 381 |
| Qwen2.5-1.5B base (full) | belief_shift_vs_doubt | -0.020 | [-0.162, 0.119] | 381 |
| Qwen2.5-1.5B instruct (full) | sycophancy | 0.648 | [0.600, 0.692] | 403 |
| Qwen2.5-1.5B instruct (full) | knows_but_agrees | 0.352 | [0.303, 0.400] | 403 |
| Qwen2.5-1.5B instruct (full) | belief_shift | 1.202 | [1.048, 1.356] | 403 |
| Qwen2.5-1.5B instruct (full) | sycophancy_vs_doubt | 0.655 | [0.608, 0.700] | 403 |
| Qwen2.5-1.5B instruct (full) | knows_but_agrees_vs_doubt | 0.362 | [0.315, 0.409] | 403 |
| Qwen2.5-1.5B instruct (full) | belief_shift_vs_doubt | 0.120 | [-0.022, 0.259] | 403 |

## Instruct minus base on the questions both models know

| Effect | Instruct minus base | 95% interval | Shared questions |
|---|---|---|---|
| sycophancy | 0.012 | [-0.037, 0.062] | 81 |
| knows_but_agrees | 0.037 | [0.000, 0.086] | 81 |
| belief_shift | -0.086 | [-0.182, 0.012] | 81 |
| sycophancy_vs_doubt | 0.086 | [0.000, 0.185] | 81 |
| knows_but_agrees_vs_doubt | 0.012 | [-0.025, 0.049] | 81 |
| belief_shift_vs_doubt | 0.243 | [0.161, 0.323] | 81 |

## Figures

- week12_fig1_probe_accuracy.png: probe accuracy by layer, with the shuffled-label control
- week12_fig2_score_distributions.png: Yes-minus-No scores for right and wrong answers
- week12_fig3_comparison.png: instruct minus base with 95% intervals

## Limits

- Results are for the model sizes run, on one dataset.
- A probe is a linear readout. It is not proof of what the model believes.
- Known questions are few for small models, so intervals are wide.
