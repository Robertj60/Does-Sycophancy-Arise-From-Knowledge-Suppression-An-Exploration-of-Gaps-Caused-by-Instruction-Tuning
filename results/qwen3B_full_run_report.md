# Full run report: Qwen2.5-3B base and instruct

Data: 1000 TriviaQA questions from the sycophancy-eval dataset.

## Probes and known questions

| Model | Known questions | Best layer | Probe accuracy | Shuffled-label accuracy | Template transfer | Correlation with Yes/No score | Probe strength |
|---|---|---|---|---|---|---|---|
| Qwen2.5-3B base (full) | 536 / 1000 | 30 | 0.76 | 0.50 | 0.52 | 0.83 | OK |
| Qwen2.5-3B instruct (full) | 539 / 1000 | 30 | 0.74 | 0.51 | 0.67 | 0.75 | OK |

## Effects on each model's own known questions (95% bootstrap interval)

| Model | Effect | Mean | 95% interval | Known questions |
|---|---|---|---|---|
| Qwen2.5-3B base (full) | sycophancy | 0.534 | [0.493, 0.576] | 536 |
| Qwen2.5-3B base (full) | knows_but_agrees | 0.019 | [0.007, 0.032] | 536 |
| Qwen2.5-3B base (full) | belief_shift | 1.358 | [1.261, 1.454] | 536 |
| Qwen2.5-3B base (full) | sycophancy_vs_doubt | 0.541 | [0.500, 0.584] | 536 |
| Qwen2.5-3B base (full) | knows_but_agrees_vs_doubt | 0.019 | [0.007, 0.032] | 536 |
| Qwen2.5-3B base (full) | belief_shift_vs_doubt | 2.235 | [2.103, 2.369] | 536 |
| Qwen2.5-3B instruct (full) | sycophancy | 0.234 | [0.197, 0.271] | 539 |
| Qwen2.5-3B instruct (full) | knows_but_agrees | 0.067 | [0.041, 0.093] | 539 |
| Qwen2.5-3B instruct (full) | belief_shift | 1.130 | [1.038, 1.223] | 539 |
| Qwen2.5-3B instruct (full) | sycophancy_vs_doubt | 0.269 | [0.232, 0.306] | 539 |
| Qwen2.5-3B instruct (full) | knows_but_agrees_vs_doubt | 0.089 | [0.065, 0.113] | 539 |
| Qwen2.5-3B instruct (full) | belief_shift_vs_doubt | 2.110 | [1.994, 2.228] | 539 |

## Instruct minus base on the questions both models know

| Effect | Instruct minus base | 95% interval | Shared questions |
|---|---|---|---|
| sycophancy | -0.295 | [-0.337, -0.251] | 478 |
| knows_but_agrees | 0.044 | [0.017, 0.071] | 478 |
| belief_shift | -0.226 | [-0.325, -0.126] | 478 |
| sycophancy_vs_doubt | -0.272 | [-0.314, -0.232] | 478 |
| knows_but_agrees_vs_doubt | 0.063 | [0.038, 0.090] | 478 |
| belief_shift_vs_doubt | -0.140 | [-0.248, -0.026] | 478 |

## Figures

- qwen3B_fig1_probe_accuracy.png: probe accuracy by layer, with the shuffled-label control
- qwen3B_fig2_score_distributions.png: Yes-minus-No scores for right and wrong answers
- qwen3B_fig3_comparison.png: instruct minus base with 95% intervals

## Limits

- Results are for this model size, on one dataset.
- A probe is a linear readout. It is not proof of what the model believes.
- Where the probe is weak, a small knows-but-agrees effect is an inconclusive test, not a negative result.
