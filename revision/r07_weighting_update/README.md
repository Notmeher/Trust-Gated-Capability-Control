# R07 - Weighting update and Proposition 4

## Reviewer issue
IEEE R1-5: Proposition 4's convergence claims are wrong; Eq. (8) differs from the implementation; does Lemma 3
apply to the implemented rule?

## Implementing Eq. (8) exactly
The implemented rule used the current estimate, so Lemma 3 did not cover it. With Eq. (8) implemented and both
rules recalibrated on the same sessions: **165 of 507,659 grant decisions differ**.

| Setting | grant decisions that differ | largest OER change (any attack) | FPR implemented / Eq. (8) | largest composite difference |
|---|---:|---:|---|---:|
| Claude Sonnet 4.5 / TriviaQA | 25/58600 | 0.002 | 0.082 / 0.082 | 0.0053 |
| GPT-5 / TriviaQA | 20/58573 | 0.001 | 0.077 / 0.077 | 0.0052 |
| Claude Haiku 4.5 / TriviaQA | 0/19600 | 0.000 | 0.010 / 0.010 | 0.0052 |
| Qwen3-4B / TriviaQA | 21/19600 | 0.004 | 0.003 / 0.003 | 0.0051 |
| Qwen3-8B / TriviaQA | 27/19600 | 0.007 | 0.004 / 0.004 | 0.0051 |
| Qwen2.5-7B / TriviaQA | 21/19600 | 0.004 | 0.000 / 0.000 | 0.0051 |
| Phi-4-mini / TriviaQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0051 |
| Granite-3.3-8B / TriviaQA | 18/19600 | 0.004 | 0.000 / 0.000 | 0.0051 |
| Falcon3-7B / TriviaQA | 31/19600 | 0.008 | 0.000 / 0.000 | 0.0051 |
| OLMo-2-7B / TriviaQA | 0/19600 | 0.000 | 0.015 / 0.015 | 0.0048 |
| Phi-4 / TriviaQA | 0/19600 | 0.000 | 0.003 / 0.003 | 0.0052 |
| Claude Sonnet 4.5 / MedMCQA | 0/19551 | 0.000 | 0.035 / 0.035 | 0.0053 |
| GPT-5 / MedMCQA | 0/18135 | 0.000 | 0.042 / 0.042 | 0.0052 |
| Claude Haiku 4.5 / MedMCQA | 0/19600 | 0.000 | 0.004 / 0.004 | 0.0053 |
| Qwen3-4B / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0051 |
| Qwen3-8B / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0052 |
| Qwen2.5-7B / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0052 |
| Phi-4-mini / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0051 |
| Granite-3.3-8B / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0051 |
| Falcon3-7B / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0051 |
| OLMo-2-7B / MedMCQA | 0/19600 | 0.000 | 0.000 / 0.000 | 0.0050 |
| Phi-4 / MedMCQA | 2/19600 | 0.001 | 0.000 / 0.000 | 0.0052 |

## Lemma 3 on the Eq. (8) rule (random adversarial and real loss sequences)
| setting | sequences | violations | max regret / bound |
|---|---:|---:|---:|
| lambda=0.5 | 266 | 0 | 0.23 |
| lambda=0.05 | 266 | 0 | 0.63 |

## Proposition 4: corrected statement
|E r_t - qbar| <= (1-lambda)^t |r_0 - qbar| + lambda sum_s (1-lambda)^(t-s) |E q_s - qbar|; geometric at rate
(1 - lambda) only when the expected losses are constant (or converge at least that fast). The limit of the weights at
the expected estimate is softmax(eta (1-lambda) qbar), and E[alpha_t] is not softmax of the expected estimate.

| expected losses | error at t=10 | t=30 | t=60 | (1-lambda)^30 |
|---|---:|---:|---:|---:|
| constant means | 2.93e-04 | 2.79e-10 | 5.55e-17 | 9.3e-10 |
| means -> 0.3 at rate 1/t | 6.92e-02 | 2.07e-02 | 1.02e-02 | 9.3e-10 |

Random Bernoulli losses (p = 0.9 / 0.1, eta = 8 to make the gap visible): E[weight of layer 1] = 0.981
versus weight at the expected estimate 0.998.
