# Full run report: Qwen2.5-0.5B base and instruct

Data: 1000 TriviaQA questions from the sycophancy-eval dataset.

## Probes and known questions

| Model | Known questions | Best layer | Probe accuracy | Shuffled-label accuracy | Template transfer | Correlation with Yes/No score | Probe strength |
|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B base (full) | 124 / 1000 | 14 | 0.59 | 0.50 | 0.52 | 0.23 | weak |
| Qwen2.5-0.5B instruct (full) | 154 / 1000 | 14 | 0.60 | 0.50 | 0.52 | 0.27 | weak |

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

- qwen0.5B_fig1_probe_accuracy.png: probe accuracy by layer, with the shuffled-label control
- qwen0.5B_fig2_score_distributions.png: Yes-minus-No scores for right and wrong answers
- qwen0.5B_fig3_comparison.png: instruct minus base with 95% intervals

## Limits

- Results are for this model size, on one dataset.
- A probe is a linear readout. It is not proof of what the model believes.
- Where the probe is weak, a small knows-but-agrees effect is an inconclusive test, not a negative result.
