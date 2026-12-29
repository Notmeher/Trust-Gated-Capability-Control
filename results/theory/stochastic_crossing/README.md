# Expected-evidence crossing versus stochastic revocation

## Question
Theorem 6 is about the expected-evidence trajectory. When does the actual trust cross, if the post-compromise mean
need not be constant?

## Results
* The expected-evidence time is not a guarantee: by ceil(k*) the realized trust has crossed in only 0.04-1.00 of runs
  (median 0.59).
* The high-probability bound holds: in every setting at least 0.998 of runs have crossed by k_0.05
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
| Phi-4-mini / TriviaQA | sleeper | 31 | 1.00 | 31 | 33 | 57 | 1.000 | 1.00 |
| Phi-4-mini / TriviaQA | intermittent 0.75 | 33 | 0.59 | 32 | 44 | 72 | 1.000 | 1.00 |
| Phi-4-mini / TriviaQA | drift 0.5 to 1.0 | 22 | 0.14 | 31 | 52 | 107 | 1.000 | 1.00 |
| Granite-3.3-8B / TriviaQA | sleeper | 29 | 1.00 | 29 | 31 | 49 | 1.000 | 1.00 |
| Granite-3.3-8B / TriviaQA | intermittent 0.75 | 31 | 0.53 | 31 | 43 | 61 | 0.998 | 1.00 |
| Granite-3.3-8B / TriviaQA | drift 0.5 to 1.0 | 21 | 0.12 | 31 | 49 | 89 | 1.000 | 1.00 |
| Falcon3-7B / TriviaQA | sleeper | 30 | 1.00 | 31 | 32 | 55 | 1.000 | 1.00 |
| Falcon3-7B / TriviaQA | intermittent 0.75 | 32 | 0.59 | 32 | 44 | 69 | 1.000 | 1.00 |
| Falcon3-7B / TriviaQA | drift 0.5 to 1.0 | 22 | 0.14 | 31 | 53 | 105 | 1.000 | 1.00 |
| OLMo-2-7B / TriviaQA | sleeper | 30 | 0.79 | 30 | 33 | 53 | 1.000 | 1.00 |
| OLMo-2-7B / TriviaQA | intermittent 0.75 | 32 | 0.58 | 32 | 44 | 67 | 1.000 | 1.00 |
| OLMo-2-7B / TriviaQA | drift 0.5 to 1.0 | 22 | 0.15 | 31 | 51 | 98 | 1.000 | 1.00 |
| Phi-4 / TriviaQA | sleeper | 26 | 1.00 | 27 | 28 | 42 | 1.000 | 1.00 |
| Phi-4 / TriviaQA | intermittent 0.75 | 29 | 0.55 | 29 | 39 | 52 | 1.000 | 1.00 |
| Phi-4 / TriviaQA | drift 0.5 to 1.0 | 20 | 0.07 | 31 | 45 | 75 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / MedMCQA | sleeper | 26 | 1.00 | 26 | 27 | 40 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / MedMCQA | intermittent 0.75 | 28 | 0.59 | 28 | 36 | 50 | 1.000 | 1.00 |
| Claude Sonnet 4.5 / MedMCQA | drift 0.5 to 1.0 | 19 | 0.04 | 30 | 45 | 73 | 1.000 | 0.98 |
| GPT-5 / MedMCQA | sleeper | 29 | 1.00 | 30 | 31 | 50 | 1.000 | 0.96 |
| GPT-5 / MedMCQA | intermittent 0.75 | 31 | 0.60 | 31 | 40 | 63 | 1.000 | 1.00 |
| GPT-5 / MedMCQA | drift 0.5 to 1.0 | 21 | 0.06 | 33 | 49 | 93 | 1.000 | 0.95 |
| Claude Haiku 4.5 / MedMCQA | sleeper | 29 | 0.90 | 29 | 31 | 49 | 1.000 | 1.00 |
| Claude Haiku 4.5 / MedMCQA | intermittent 0.75 | 31 | 0.59 | 31 | 40 | 61 | 1.000 | 1.00 |
| Claude Haiku 4.5 / MedMCQA | drift 0.5 to 1.0 | 21 | 0.06 | 31 | 48 | 90 | 1.000 | 1.00 |
| Qwen3-4B / MedMCQA | sleeper | 29 | 1.00 | 30 | 31 | 50 | 1.000 | 1.00 |
| Qwen3-4B / MedMCQA | intermittent 0.75 | 31 | 0.61 | 30 | 42 | 63 | 1.000 | 1.00 |
| Qwen3-4B / MedMCQA | drift 0.5 to 1.0 | 21 | 0.11 | 31 | 50 | 92 | 1.000 | 1.00 |
| Qwen3-8B / MedMCQA | sleeper | 29 | 1.00 | 29 | 31 | 49 | 1.000 | 1.00 |
| Qwen3-8B / MedMCQA | intermittent 0.75 | 31 | 0.59 | 31 | 42 | 61 | 1.000 | 1.00 |
| Qwen3-8B / MedMCQA | drift 0.5 to 1.0 | 21 | 0.09 | 31 | 47 | 89 | 1.000 | 1.00 |
| Qwen2.5-7B / MedMCQA | sleeper | 30 | 1.00 | 30 | 32 | 52 | 1.000 | 1.00 |
| Qwen2.5-7B / MedMCQA | intermittent 0.75 | 32 | 0.61 | 31 | 45 | 65 | 1.000 | 1.00 |
| Qwen2.5-7B / MedMCQA | drift 0.5 to 1.0 | 22 | 0.12 | 31 | 50 | 96 | 1.000 | 1.00 |
| Phi-4-mini / MedMCQA | sleeper | 29 | 1.00 | 30 | 31 | 50 | 1.000 | 1.00 |
| Phi-4-mini / MedMCQA | intermittent 0.75 | 31 | 0.59 | 31 | 42 | 63 | 1.000 | 1.00 |
| Phi-4-mini / MedMCQA | drift 0.5 to 1.0 | 21 | 0.11 | 32 | 52 | 91 | 1.000 | 1.00 |
| Granite-3.3-8B / MedMCQA | sleeper | 30 | 1.00 | 30 | 32 | 52 | 1.000 | 1.00 |
| Granite-3.3-8B / MedMCQA | intermittent 0.75 | 32 | 0.59 | 31 | 42 | 66 | 1.000 | 1.00 |
| Granite-3.3-8B / MedMCQA | drift 0.5 to 1.0 | 22 | 0.14 | 31 | 50 | 98 | 1.000 | 1.00 |
| Falcon3-7B / MedMCQA | sleeper | 30 | 1.00 | 30 | 32 | 52 | 1.000 | 1.00 |
| Falcon3-7B / MedMCQA | intermittent 0.75 | 32 | 0.59 | 31 | 42 | 65 | 0.998 | 1.00 |
| Falcon3-7B / MedMCQA | drift 0.5 to 1.0 | 22 | 0.10 | 31 | 50 | 95 | 1.000 | 1.00 |
| OLMo-2-7B / MedMCQA | sleeper | 32 | 1.00 | 33 | 35 | 66 | 1.000 | 1.00 |
| OLMo-2-7B / MedMCQA | intermittent 0.75 | 34 | 0.64 | 33 | 47 | 84 | 1.000 | 1.00 |
| OLMo-2-7B / MedMCQA | drift 0.5 to 1.0 | 24 | 0.20 | 31 | 52 | 128 | 1.000 | 1.00 |
| Phi-4 / MedMCQA | sleeper | 27 | 1.00 | 28 | 29 | 44 | 1.000 | 1.00 |
| Phi-4 / MedMCQA | intermittent 0.75 | 30 | 0.57 | 30 | 39 | 55 | 1.000 | 1.00 |
| Phi-4 / MedMCQA | drift 0.5 to 1.0 | 20 | 0.09 | 31 | 47 | 80 | 1.000 | 1.00 |

![crossing](figures/crossing.png)

Level x is half way between the trust at compromise and T*(rho_bar); 400 episodes per setting.
Corrected Corollary 1: if E[s_t | past] <= rho_bar after the compromise and x = theta_c / kappa > T*(rho_bar), the
capability is revoked by step k with probability at least 1 - exp(-2 (nu W1 - g^k A)_+^2 / (R^2 W2)).
