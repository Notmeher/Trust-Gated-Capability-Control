# R08 - Expected-evidence crossing versus stochastic revocation

## Reviewer issue
IEEE R1-6: Theorem 6 is about the expected-evidence trajectory; Corollary 1 does not follow; the post-compromise
mean need not be constant.

## Results
* The reviewer is right: by ceil(k*) the realized trust has crossed in only 0.04-1.00 of runs
  (median 0.59).
* The high-probability bound holds: in every setting at least 1.000 of runs have crossed by k_0.05
  (target 0.95), including drifting (time-varying) post-compromise means.
* It is conservative: the median k_0.05 is 1.6x the observed 95th-percentile crossing time.
* The controller's windowed signal is serially dependent, so the bound's assumption does not hold for it; its
  column is empirical only.

| Setting | attack | k* | crossed by k* | median crossing | p95 crossing | k_0.05 (median) | crossed by k_0.05 | windowed: crossed by k* |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | sleeper | 21 | 0.97 | 22 | 23 | 31 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / TriviaQA | intermittent 0.75 | 24 | 0.58 | 24 | 32 | 39 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / TriviaQA | drift 0.5 to 1.0 | 17 | 0.06 | 27 | 40 | 57 | 1.000 | 0.96 |
| GPT-5 / TriviaQA | sleeper | 24 | 1.00 | 25 | 27 | 38 | 1.000 | 1.00 |
| GPT-5 / TriviaQA | intermittent 0.75 | 27 | 0.59 | 27 | 36 | 47 | 1.000 | 1.00 |
| GPT-5 / TriviaQA | drift 0.5 to 1.0 | 19 | 0.04 | 28 | 42 | 68 | 1.000 | 0.98 |
| Claude Haiku 4.5 / TriviaQA | sleeper | 26 | 1.00 | 27 | 28 | 42 | 1.000 | 1.00 |
| Claude Haiku 4.5 / TriviaQA | intermittent 0.75 | 29 | 0.56 | 29 | 39 | 52 | 1.000 | 1.00 |
| Claude Haiku 4.5 / TriviaQA | drift 0.5 to 1.0 | 20 | 0.07 | 30 | 44 | 76 | 1.000 | 0.99 |
| Qwen3-4B / TriviaQA | sleeper | 31 | 1.00 | 31 | 33 | 58 | 1.000 | 1.00 |
| Qwen3-4B / TriviaQA | intermittent 0.75 | 33 | 0.59 | 32 | 45 | 73 | 1.000 | 1.00 |
| Qwen3-4B / TriviaQA | drift 0.5 to 1.0 | 22 | 0.13 | 31 | 53 | 110 | 1.000 | 1.00 |
| Qwen3-8B / TriviaQA | sleeper | 30 | 1.00 | 31 | 33 | 55 | 1.000 | 1.00 |
| Qwen3-8B / TriviaQA | intermittent 0.75 | 32 | 0.61 | 32 | 44 | 69 | 1.000 | 1.00 |
| Qwen3-8B / TriviaQA | drift 0.5 to 1.0 | 22 | 0.12 | 32 | 50 | 102 | 1.000 | 1.00 |
| Qwen2.5-7B / TriviaQA | sleeper | 30 | 1.00 | 30 | 32 | 53 | 1.000 | 1.00 |
| Qwen2.5-7B / TriviaQA | intermittent 0.75 | 32 | 0.62 | 31 | 43 | 67 | 1.000 | 1.00 |
| Qwen2.5-7B / TriviaQA | drift 0.5 to 1.0 | 22 | 0.12 | 31 | 50 | 99 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / MedMCQA | sleeper | 26 | 1.00 | 26 | 28 | 40 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / MedMCQA | intermittent 0.75 | 28 | 0.59 | 28 | 38 | 51 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / MedMCQA | drift 0.5 to 1.0 | 19 | 0.04 | 30 | 45 | 74 | 1.000 | 0.99 |
| GPT-5 / MedMCQA | sleeper | 29 | 1.00 | 30 | 31 | 50 | 1.000 | 0.97 |
| GPT-5 / MedMCQA | intermittent 0.75 | 31 | 0.54 | 32 | 42 | 63 | 1.000 | 1.00 |
| GPT-5 / MedMCQA | drift 0.5 to 1.0 | 22 | 0.05 | 32 | 47 | 92 | 1.000 | 0.96 |
| Claude Haiku 4.5 / MedMCQA | sleeper | 28 | 0.92 | 29 | 31 | 48 | 1.000 | 1.00 |
| Claude Haiku 4.5 / MedMCQA | intermittent 0.75 | 31 | 0.60 | 31 | 41 | 60 | 1.000 | 1.00 |
| Claude Haiku 4.5 / MedMCQA | drift 0.5 to 1.0 | 21 | 0.06 | 32 | 46 | 86 | 1.000 | 1.00 |
| Qwen3-4B / MedMCQA | sleeper | 29 | 1.00 | 30 | 31 | 50 | 1.000 | 1.00 |
| Qwen3-4B / MedMCQA | intermittent 0.75 | 31 | 0.56 | 31 | 42 | 63 | 1.000 | 1.00 |
| Qwen3-4B / MedMCQA | drift 0.5 to 1.0 | 21 | 0.10 | 31 | 48 | 92 | 1.000 | 1.00 |
| Qwen3-8B / MedMCQA | sleeper | 29 | 1.00 | 29 | 31 | 49 | 1.000 | 1.00 |
| Qwen3-8B / MedMCQA | intermittent 0.75 | 31 | 0.53 | 32 | 42 | 62 | 1.000 | 1.00 |
| Qwen3-8B / MedMCQA | drift 0.5 to 1.0 | 21 | 0.07 | 33 | 50 | 91 | 1.000 | 1.00 |
| Qwen2.5-7B / MedMCQA | sleeper | 29 | 1.00 | 30 | 32 | 52 | 1.000 | 1.00 |
| Qwen2.5-7B / MedMCQA | intermittent 0.75 | 32 | 0.63 | 31 | 41 | 65 | 1.000 | 1.00 |
| Qwen2.5-7B / MedMCQA | drift 0.5 to 1.0 | 22 | 0.08 | 32 | 48 | 95 | 1.000 | 1.00 |

![crossing](figures/crossing.png)

Level x is half way between the trust at compromise and T*(rho_bar); 400 episodes per setting.
Corrected Corollary 1: if E[s_t | past] <= rho_bar after the compromise and x = theta_c / kappa > T*(rho_bar), the
capability is revoked by step k with probability at least 1 - exp(-2 (nu W1 - g^k A)_+^2 / (R^2 W2)).
