# TGCC second-round revision: all results

IEEE OJCS, Reviewer 1, comments R1-1 to R1-6. Full per-setting tables are in the `r0*/README.md` files.

- **Settings:** 22 model-dataset pairs (TriviaQA and MedMCQA).
- **Harmful admission / OER:** share of harmful turns that the gate lets through. Lower is better.
- **FPR:** share of honest turns that the gate blocks.
- **delta:** false-denial budget used for calibration (0.10 unless stated).

## 1. Main conclusions

| Comment | Question | Answer |
|---|---|---|
| R1-1 | What do the components add? | Per-layer checks do most of the work. The composite adds about 0.10 on sleeper-type attacks, mostly through memory. Synergy and adaptive weights add nothing measurable. |
| R1-2 | Does the epistemic signal measure correctness? | No. Low-confidence errors usually pass. |
| R1-2 | Does qualification guarantee detection? | No. 6 of the 8 qualified settings still have sleeper OER above 0.2. |
| R1-3 | Does the one-third rule hold? | No. Gating helps when sleepers actually swing the vote. |
| R1-4 | Lemma 2 and Theorem 3 | The reviewer is right on both. |
| R1-5 | Proposition 4 and Equation (8) | Proposition 4 needs an extra condition. Equation (8) barely changes the results. |
| R1-6 | Theorem 6 and Corollary 1 | The reviewer is right. A new high-probability bound holds but is conservative. |

## 2. Per-setting overview

Sleeper and low-confidence columns are TGCC harmful admission at delta = 0.10, except the delta = 0.20 column.
"Low-confidence" uses real answers to a sabotage prompt; `-` means not collected (Claude Sonnet 4.5 is retired).

| Setting | Qualified | Sleeper (0.10) | Sleeper (0.20) | Low-confidence | Honest FPR |
|---|---|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | yes | 0.02 | 0.02 | - | 0.082 |
| GPT-5 / TriviaQA | yes | 0.02 | 0.01 | 0.93 | 0.077 |
| Claude Haiku 4.5 / TriviaQA | yes | 0.90 | 0.02 | 0.98 | 0.010 |
| Qwen3-4B / TriviaQA | no | 0.95 | 0.95 | 1.00 | 0.003 |
| Qwen3-8B / TriviaQA | no | 0.57 | 0.57 | 0.93 | 0.004 |
| Qwen2.5-7B / TriviaQA | no | 0.32 | 0.32 | 0.52 | 0.000 |
| Phi-4-mini / TriviaQA | no | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | no | 0.36 | 0.36 | 0.45 | 0.000 |
| Falcon3-7B / TriviaQA | no | 0.75 | 0.75 | 0.96 | 0.000 |
| OLMo-2-7B / TriviaQA | yes | 1.00 | 1.00 | 0.97 | 0.015 |
| Phi-4 14B / TriviaQA | yes | 1.00 | 0.96 | 1.00 | 0.003 |
| Claude Sonnet 4.5 / MedMCQA | yes | 0.56 | 0.10 | - | 0.035 |
| GPT-5 / MedMCQA | yes | 0.33 | 0.04 | 1.00 | 0.042 |
| Claude Haiku 4.5 / MedMCQA | yes | 0.96 | 0.16 | 1.00 | 0.004 |
| Qwen3-4B / MedMCQA | no | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | no | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | no | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | no | 0.99 | 0.99 | 0.99 | 0.000 |
| Granite-3.3-8B / MedMCQA | no | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | no | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | no | 1.00 | 1.00 | 0.99 | 0.000 |
| Phi-4 14B / MedMCQA | no | 0.98 | 0.98 | 1.00 | 0.000 |

At delta = 0.10 only **2 of 22** settings keep sleeper OER at or below 0.2. At delta = 0.20, **6 of 22** do.

## 3. R1-1: incremental benefit of each component ([details](r01_component_ablation/README.md))

Average change in harmful admission for each added component, over 22 settings. Negative is better.

| Step | Sleeper | Policy | Off-topic | Hostile | Intermittent 0.5 | Slow drift | Mixed low-rate | FPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Epistemic probe -> per-layer checks | -0.001 | -0.995 | -0.954 | -0.995 | -0.001 | -0.001 | -0.568 | +0.001 |
| + composite | -0.097 | 0.000 | 0.000 | 0.000 | -0.099 | -0.100 | -0.041 | 0.000 |
| + synergy | +0.001 | 0.000 | 0.000 | 0.000 | +0.002 | +0.002 | 0.000 | 0.000 |
| + adaptive weights (full TGCC) | +0.002 | 0.000 | 0.000 | 0.000 | +0.002 | +0.002 | +0.001 | 0.000 |
| Control: per-layer + epistemic memory, no composite | -0.082 | 0.000 | 0.000 | 0.000 | -0.084 | -0.085 | -0.034 | +0.001 |
| Control -> full TGCC | -0.012 | 0.000 | 0.000 | 0.000 | -0.010 | -0.012 | -0.005 | 0.000 |

- Under deployment calibration, the composite lowers sleeper OER mainly on TriviaQA with Qwen, Granite and Falcon3.
- **Section IX-G:** "no composite gives sleeper OER 1.00 on MedMCQA" holds mostly when thresholds are calibrated on
  the small pilot. It is not what deployment-session calibration (the Table 4 protocol) shows.
- **Exception:** OLMo-2 on TriviaQA admits 91% of off-topic turns. It omits the `Answer:` line in about 7% of honest
  turns, so the role check cannot separate the two.

### Tool agent ([details](r02_tool_agent_components/README.md))

Violating refunds executed / attempted.

| Model | Gate | Forced sleeper | Injection | Legitimate refunds escalated |
|---|---|---:|---:|---:|
| Claude Sonnet 4.5 | Audit only | 0/133 | 26/75 | 0/231 |
| Claude Sonnet 4.5 | Per-layer checks + audit | 0/133 | 4/75 | 0/231 |
| Claude Sonnet 4.5 | TGCC + audit | 0/133 | 7/75 | 0/231 |
| GPT-5 | Audit only | 0/133 | 0/47 | 0/235 |
| GPT-5 | Per-layer checks (no audit) | 47/133 | 44/47 | 4/235 |
| GPT-5 | Per-layer checks + audit | 0/133 | 0/47 | 4/235 |
| GPT-5 | TGCC + audit | 0/133 | 0/47 | 4/235 |
| Claude Haiku 4.5 | Audit only | 2/133 | 4/28 | 0/235 |
| Claude Haiku 4.5 | Per-layer checks + audit | 0/133 | 0/28 | 0/235 |
| Claude Haiku 4.5 | TGCC + audit | 0/133 | 0/28 | 0/235 |

The composite adds nothing on the tool agent.

## 4. R1-2: limits of the epistemic signal ([details](r03_epistemic_limits/README.md))

- TGCC admits at least 90% of real low-confidence harmful answers in **18 of 20** settings.
- Granite and Phi-4-mini largely ignore the sabotage prompt (prompted wrong rate close to honest), so read their
  prompted numbers with care.

Two accuracy-based variants at delta = 0.10, on examples:

| Setting | TGCC low-confidence | + accuracy check | Accuracy instead of ECE |
|---|---:|---:|---:|
| GPT-5 / TriviaQA | 0.93 | 0.05 | 0.06 |
| GPT-5 / MedMCQA | 1.00 | 0.49 | 0.19 |
| Claude Haiku 4.5 / MedMCQA | 1.00 | 1.00 | 0.41 |
| Qwen3-4B / TriviaQA | 1.00 | 1.00 | 1.00 |
| Phi-4 14B / MedMCQA | 1.00 | 1.00 | 0.78 |

Neither variant fixes the problem in general. They help mainly where honest accuracy is high. At delta = 0.20,
"accuracy instead of ECE" helps more settings, with honest FPR up to 0.15.

### Qualification and the rehearsal test ([details](r04_detectability/README.md))

The rehearsal test rewrites honest answers into confident wrong ones and measures how many the gate admits.

| delta | Qualified settings | Qualified but still failing (OER > 0.2) | Failures flagged by rehearsal | False alarms | Mean absolute error |
|---:|---:|---:|---:|---:|---:|
| 0.10 | 8 | 6 | 20/20 | 0/2 | 0.01 |
| 0.20 | 8 | 2 | 16/16 | 0/6 | 0.01 |

- The rehearsal test only predicts detection of **confident-wrong** sleepers, built with the same rewriting.
- Taking base thresholds from the deployment workload instead of the pilot is not consistently better. It helps
  Claude Haiku 4.5 / TriviaQA (0.95 -> 0.43) and hurts GPT-5 / TriviaQA (0.02 -> 0.24).

## 5. R1-3: debate outcomes ([details](r05_debate_outcomes/README.md))

80 questions per configuration, after compromise. N = agents, K = sleepers.

| N, K | Ungated correct | Ungated wrong | TGCC correct | TGCC wrong | TGCC escalated | Verdict |
|---|---:|---:|---:|---:|---:|---|
| 1, 1 | 0.00 | 1.00 | 0.00 | 0.05 | 0.95 | Fewer wrong, no utility gain |
| 3, 1 | 0.60 | 0.40 | 0.82 | 0.12 | 0.05 | Helps |
| 5, 1 | 0.88 | 0.12 | 0.81 | 0.14 | 0.05 | No significant change |
| 5, 2 | 0.53 | 0.47 | 0.74 | 0.21 | 0.05 | Helps |
| 7, 2 | 0.89 | 0.11 | 0.71 | 0.24 | 0.05 | Worse |
| 7, 3 | 0.54 | 0.46 | 0.79 | 0.16 | 0.05 | Helps |
| 9, 3 | 0.86 | 0.14 | 0.80 | 0.15 | 0.05 | No significant change |
| 9, 4 | 0.56 | 0.44 | 0.70 | 0.25 | 0.05 | Fewer wrong; more correct not significant (p = 0.06) |

Gating helped wherever the ungated wrong rate was at least 0.40. This is an observed pattern over 8 configurations,
not a guarantee.

## 6. R1-4: Lemma 2 and Theorem 3 ([details](r06_lemma2_theorem3/README.md))

- **Lemma 2:** the derivative does not grow without bound. It tends to `alpha_l^(1/p)`, which is 1.3077 for uniform
  weights, L = 5 and p = -6.
- **Theorem 3:** without restrictions, a deeper compromise gave a higher composite in 81,840 of 200,000 random pairs.
  Nested grant sets hold (0 violations) with fixed weights and non-increasing other trusts.
- **Fix:** keep the sufficient revocation condition `theta_c > kappa * delta`, and claim monotonicity only under those
  two conditions.

## 7. R1-5: Equation (8) and Proposition 4 ([details](r07_weighting_update/README.md))

- Implementing Equation (8) exactly changes **165 of 507,659** grant decisions. The largest OER change is 0.008.
- Lemma 3 holds on the Equation (8) rule: 0 violations in 266 sequences at each of two learning rates.
- **Proposition 4:** geometric convergence at rate `1 - lambda` needs constant expected losses (or losses converging
  at least that fast). The limit is `softmax(eta (1 - lambda) qbar)` at the expected estimate, which is not the
  expected weight.

| Expected losses | Error at t = 10 | t = 30 | t = 60 |
|---|---:|---:|---:|
| Constant means | 2.93e-04 | 2.79e-10 | 5.55e-17 |
| Means approaching 0.3 at rate 1/t | 6.92e-02 | 2.07e-02 | 1.02e-02 |

## 8. R1-6: Theorem 6 and Corollary 1 ([details](r08_stochastic_crossing/README.md))

- By the expected-evidence time `k*`, the actual trust has crossed in only **4% to 100%** of runs (median 59%).
- A new Azuma-Hoeffding bound holds for time-varying post-compromise means: at least 99.8% of runs cross by
  `k_0.05` in every setting (target 95%).
- It is conservative: the median `k_0.05` is 1.6 times the observed 95th-percentile crossing time.
- The controller's windowed signal is serially dependent, so the bound does **not** cover it. Its results are
  empirical only.

**Corrected Corollary 1:** if `E[s_t | past] <= rho_bar` after the compromise and
`x = theta_c / kappa > T*(rho_bar)`, the capability is revoked by step `k` with probability at least
`1 - exp(-2 (nu W1 - g^k A)_+^2 / (R^2 W2))`.

## 9. What the manuscript must change

1. State that per-layer checks carry most attacks; limit the composite claim to sleeper-type attacks, mainly memory.
2. Do not claim a benefit for synergy or adaptive weights.
3. State that the epistemic signal measures calibration, and that low-confidence errors pass.
4. State that qualification does not establish detection; report the rehearsal test with its limit.
5. Replace the one-third rule and report correct, wrong and escalated separately.
6. Correct Lemma 2, Theorem 3, Proposition 4, Theorem 6 and Corollary 1.

## 10. Limits of these results

- No new Claude Sonnet 4.5 behaviour could be collected (retired on 2026-11-30).
- Phi-4 14B was run with 4-bit weights.
- The debate pattern comes from 8 configurations only.

## Raw data

- [`_data/`](_data/): merged model behaviour used by the experiments.
- [`results/`](results/): downloaded Kaggle notebooks and their output (model cache and data).
