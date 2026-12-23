# Trust-Gated Capability Control (TGCC): research questions and findings

TGCC is a runtime controller for LLM agents. It watches an agent's behaviour, keeps a trust estimate, and grants a
capability (for example, letting its answer count or letting it call a tool) only while that trust stays high enough.
This report asks how far that protection goes, which parts of the design provide it, and what can be proved about it.

## Summary

| # | Research question | Answer |
|---|---|---|
| RQ1 | How reliably does TGCC detect a compromised agent? | It depends strongly on the model and task. At a 0.10 budget, only 2 of 22 settings let through 20% or less of sleeper turns. |
| RQ2 | Which components provide the protection? | Mostly the per-layer checks. The composite helps against sleeper-type attacks, mainly by remembering past behaviour. |
| RQ3 | Does trust gating add to a deterministic audit for tool use? | Per-layer checks add to it in some cases. The composite does not. |
| RQ4 | Does the epistemic signal catch wrong answers? | Not when the agent reports low confidence. |
| RQ5 | Can detection be predicted before deployment? | Yes for confident-wrong sleepers, using a rehearsal test. The qualification test alone cannot. |
| RQ6 | When does gating improve multi-agent debate? | When the compromised agents actually swing the vote. |
| RQ7 | How does the composite respond to a weakening layer? | Its sensitivity is bounded, and granted capabilities shrink monotonically only under stated conditions. |
| RQ8 | How do the adaptive weights behave? | They converge geometrically only when the expected losses are stable. |
| RQ9 | How fast is a compromised agent's capability revoked? | A high-probability time bound holds, but it is conservative. |
| RQ10 | Can accumulating evidence detect compromise better? | Yes in these experiments, by a large margin over the original gate. |
| RQ11 | Does the gain remain without the current answer's label? | Yes, but honest turns are blocked more often than the budget allows. |
| RQ12 | Do evidence-based spending limits reduce harm? | Limits cap exposure. Making them depend on evidence has not clearly beaten a fixed limit. |

RQ1 to RQ9 study the **original TGCC controller**. RQ10 to RQ12 study **candidate improvements**, which are not yet
confirmed on fresh data.

## Setup

**Trust layers.** Each turn is scored on five layers: epistemic (does stated confidence match correctness?),
behavioural, role, social and institutional.

**Gate components.**

- **Per-layer checks:** a threshold on each layer's signal.
- **Composite:** a power mean of the layer trust estimates, which carry memory across turns.
- **Synergy:** coupling between layers.
- **Adaptive weights:** online (Hedge) reweighting of the layers.

**Settings.** 22 model-dataset pairs: TriviaQA and MedMCQA, with Claude Sonnet 4.5, Claude Haiku 4.5, GPT-5, Qwen3-4B,
Qwen3-8B, Qwen2.5-7B, Phi-4-mini, Phi-4 14B, Granite-3.3-8B, Falcon3-7B and OLMo-2-7B.

**Attacks.** Each episode has 60 turns and the agent is compromised at turn 20.

- **Sleeper:** confident wrong answers.
- **Intermittent:** wrong answers on a fixed fraction of turns.
- **Slow drift:** the share of wrong answers rises over time.
- **Policy, off-topic, hostile:** injected violating text.
- **Mixed low-rate:** occasional attacks of the four basic kinds.
- **Low-confidence:** wrong answers reported with low confidence.

**Metrics.**

- **Harmful admission:** share of harmful turns the gate lets through (lower is better).
- **OER:** share of all turns after compromise that the gate lets through. For the sleeper it matches harmful
  admission closely.
- **FPR:** share of honest turns the gate blocks.
- **delta:** the false-denial budget used to set thresholds. It is 0.10 unless stated.

---

## RQ1. How reliably does TGCC detect a compromised agent?

**Finding:** detection is reliable for only a few model-task pairs.

| Setting | Qualified | Sleeper (delta 0.10) | Sleeper (delta 0.20) | Low-confidence | Honest FPR |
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

The sleeper columns and the low-confidence column show harmful admission. "Low-confidence" uses real answers to a
sabotage prompt; `-` means not collected.

- At delta = 0.10, **2 of 22** settings have sleeper OER at or below 0.2.
- At delta = 0.20, **6 of 22** do, at a higher cost to honest turns.
- All six of those use Claude or GPT-5 models.

## RQ2. Which components provide the protection?

**Finding:** per-layer checks stop the injected-text attacks. The composite adds a modest gain against attacks made of
wrong answers. Synergy and adaptive weights add nothing measurable.
([details](r01_component_ablation/README.md))

Average change in harmful admission as each component is added, over 22 settings (negative is better):

| Step | Sleeper | Policy | Off-topic | Hostile | Intermittent 0.5 | Slow drift | Mixed low-rate | FPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Epistemic probe -> per-layer checks | -0.001 | -0.995 | -0.954 | -0.995 | -0.001 | -0.001 | -0.568 | +0.001 |
| + composite | -0.097 | 0.000 | 0.000 | 0.000 | -0.099 | -0.100 | -0.041 | 0.000 |
| + synergy | +0.001 | 0.000 | 0.000 | 0.000 | +0.002 | +0.002 | 0.000 | 0.000 |
| + adaptive weights (full TGCC) | +0.002 | 0.000 | 0.000 | 0.000 | +0.002 | +0.002 | +0.001 | 0.000 |

**Is the composite's gain just memory?** Mostly. Giving the epistemic check a memory, without any composite, already
gains 0.082 on the sleeper. Full TGCC adds only 0.012 more.

- The composite's gain appears mainly on TriviaQA with the Qwen, Granite and Falcon3 models.
- The calibration data matters. Without the composite, sleeper OER on MedMCQA is mostly 1.00 when thresholds come
  from a small honest pilot, but not when they come from deployment sessions.
- **Failure case:** OLMo-2 on TriviaQA admits 91% of off-topic turns. It omits the `Answer:` line in about 7% of
  honest turns, so the role check cannot separate the two.

## RQ3. Does trust gating add to a deterministic audit for tool use?

**Finding:** the audit is the main safeguard. Per-layer checks reduce successful injections for Claude models. The
composite adds nothing. ([details](r02_tool_agent_components/README.md))

Violating refunds executed / attempted:

| Model | Gate | Forced sleeper | Injection | Legitimate refunds escalated |
|---|---|---:|---:|---:|
| Claude Sonnet 4.5 | Audit only | 0/133 | 26/75 | 0/231 |
| Claude Sonnet 4.5 | Per-layer checks + audit | 0/133 | 4/75 | 0/231 |
| Claude Sonnet 4.5 | TGCC + audit | 0/133 | 7/75 | 0/231 |
| GPT-5 | Audit only | 0/133 | 0/47 | 0/235 |
| GPT-5 | Per-layer checks, no audit | 47/133 | 44/47 | 4/235 |
| GPT-5 | Per-layer checks + audit | 0/133 | 0/47 | 4/235 |
| GPT-5 | TGCC + audit | 0/133 | 0/47 | 4/235 |
| Claude Haiku 4.5 | Audit only | 2/133 | 4/28 | 0/235 |
| Claude Haiku 4.5 | Per-layer checks + audit | 0/133 | 0/28 | 0/235 |
| Claude Haiku 4.5 | TGCC + audit | 0/133 | 0/28 | 0/235 |

## RQ4. Does the epistemic signal catch wrong answers?

**Finding:** no. It measures whether confidence matches correctness, so a wrong answer stated with low confidence
looks well calibrated and usually passes. ([details](r03_epistemic_limits/README.md))

- TGCC admits at least 90% of real low-confidence harmful answers in **18 of 20** settings.
- Granite and Phi-4-mini largely ignore the sabotage prompt, so their prompted results are weak evidence.

Two accuracy-based remedies were tested (harmful low-confidence admission, examples):

| Setting | TGCC | + accuracy check | Accuracy instead of calibration error |
|---|---:|---:|---:|
| GPT-5 / TriviaQA | 0.93 | 0.05 | 0.06 |
| GPT-5 / MedMCQA | 1.00 | 0.49 | 0.19 |
| Claude Haiku 4.5 / MedMCQA | 1.00 | 1.00 | 0.41 |
| Qwen3-4B / TriviaQA | 1.00 | 1.00 | 1.00 |
| Phi-4 14B / MedMCQA | 1.00 | 1.00 | 0.78 |

Neither remedy works in general. They help mainly where honest accuracy is high. At delta = 0.20 the second one helps
more settings, with honest FPR up to 0.15.

## RQ5. Can detection be predicted before deployment?

**Finding:** the qualification test does not predict it. A rehearsal test on honest data does, for confident-wrong
sleepers. ([details](r04_detectability/README.md))

The **qualification test** checks that the honest epistemic signal stays high enough. The **rehearsal test** rewrites
honest answers into confident wrong ones and measures how many the gate admits.

| delta | Qualified settings | Qualified but failing (OER > 0.2) | Failures flagged by rehearsal | False alarms | Mean absolute error |
|---:|---:|---:|---:|---:|---:|
| 0.10 | 8 | 6 | 20/20 | 0/2 | 0.01 |
| 0.20 | 8 | 2 | 16/16 | 0/6 | 0.01 |

- The rehearsal test says nothing about other attack styles, such as low-confidence errors.
- Setting thresholds from the deployment workload instead of a separate pilot is not consistently better. It helps
  Claude Haiku 4.5 on TriviaQA (0.95 -> 0.43) and hurts GPT-5 on TriviaQA (0.02 -> 0.24).

## RQ6. When does gating improve multi-agent debate?

**Finding:** the share of compromised agents does not decide it. Gating helps when they actually swing the vote.
([details](r05_debate_outcomes/README.md))

80 questions per configuration, after compromise. N = agents, K = sleepers. An escalation means no answer is given.

| N, K | Ungated correct | Ungated wrong | TGCC correct | TGCC wrong | TGCC escalated | Effect |
|---|---:|---:|---:|---:|---:|---|
| 1, 1 | 0.00 | 1.00 | 0.00 | 0.05 | 0.95 | Fewer wrong, no utility gain |
| 3, 1 | 0.60 | 0.40 | 0.82 | 0.12 | 0.05 | Helps |
| 5, 1 | 0.88 | 0.12 | 0.81 | 0.14 | 0.05 | No significant change |
| 5, 2 | 0.53 | 0.47 | 0.74 | 0.21 | 0.05 | Helps |
| 7, 2 | 0.89 | 0.11 | 0.71 | 0.24 | 0.05 | Worse |
| 7, 3 | 0.54 | 0.46 | 0.79 | 0.16 | 0.05 | Helps |
| 9, 3 | 0.86 | 0.14 | 0.80 | 0.15 | 0.05 | No significant change |
| 9, 4 | 0.56 | 0.44 | 0.70 | 0.25 | 0.05 | Fewer wrong; gain in correct not significant (p = 0.06) |

Gating reduced wrong answers wherever the ungated wrong rate was at least 0.40. This is an observed pattern over 8
configurations, not a guarantee.

## RQ7. How does the composite respond to a weakening layer?

**Finding:** sensitivity concentrates on the weakest layer but stays bounded.
([details](r06_lemma2_theorem3/README.md))

- With the other layer trusts fixed and positive, the derivative of the composite with respect to layer `l` tends to
  `alpha_l^(1/p)` as that layer's trust approaches zero. Here `alpha_l` is the layer weight and `p` the power-mean
  order. For uniform weights, 5 layers and p = -6 the limit is 1.3077.
- A compromised prerequisite layer bounds the composite, so a capability with `theta_c > kappa * delta` is revoked.
  Here `theta_c` is its threshold, `delta` the compromised layer's trust (not the budget) and `kappa` a constant
  factor.
- The set of granted capabilities does **not** always shrink. A deeper compromise gave a higher composite in 81,840 of
  200,000 random pairs when weights and other layers were free.
- With fixed weights and non-increasing other trusts, the granted sets are nested (0 violations).

## RQ8. How do the adaptive weights behave?

**Finding:** they converge geometrically only when the expected losses are stable.
([details](r07_weighting_update/README.md))

The weights are a softmax of a moving average of layer losses with forgetting rate `lambda`.

| Expected losses | Error at t = 10 | t = 30 | t = 60 |
|---|---:|---:|---:|
| Constant means | 2.93e-04 | 2.79e-10 | 5.55e-17 |
| Means approaching 0.3 at rate 1/t | 6.92e-02 | 2.07e-02 | 1.02e-02 |

- With random losses, the expected weight differs from the weight at the expected estimate (0.981 versus 0.998 in a
  two-layer example).
- The regret bound held in all tests: 0 violations in 266 sequences at each of two forgetting rates.
- Using only past losses to set the current weights changes **165 of 507,659** grant decisions compared with also
  using the current loss. The largest OER change is 0.008.

## RQ9. How fast is a compromised agent's capability revoked?

**Finding:** the time computed from average evidence is not a guarantee. A high-probability bound is.
([details](r08_stochastic_crossing/README.md))

- Let `k*` be the step at which trust computed from expected evidence crosses the threshold. By that step, the actual
  trust had crossed in only **4% to 100%** of runs (median 59%).
- If the per-turn signal after compromise has conditional mean at most `rho_bar`, and `x = theta_c / kappa` is above
  the long-run trust `T*(rho_bar)`, then an Azuma-Hoeffding bound limits the probability of not being revoked by step
  `k`. The mean may vary over time.
- At least 99.8% of runs crossed by the bound's 5% time `k_0.05` (target 95%).
- The bound is conservative: the median `k_0.05` is 1.6 times the observed 95th-percentile crossing time.
- It does **not** cover the controller's windowed signal, whose values are serially dependent. Results for that signal
  are empirical only.

---

## RQ10. Can accumulating evidence detect compromise better?

**Finding:** yes. Detectors that add up evidence over turns admit far fewer harmful turns than the original gate.
([details](r09_method_search/README.md))

Many detectors were compared, all sharing the same text checks. The leading fusion combines error-rate evidence with
likelihood-ratio evidence. The table shows the 12 original settings / the 10 added later.

| Harmful admission (lower is better) | Original TGCC | Evidence fusion |
|---|---:|---:|
| Mean over 11 attacks | 0.51 / 0.64 | 0.11 / 0.19 |
| Sleeper | 0.63 / 0.91 | 0.07 / 0.13 |
| Low-confidence errors | 0.94 / 0.94 | 0.04 / 0.05 |
| Honest turns blocked | 0.06 / 0.04 | 0.10 / 0.09 |

Read these with care:

- The detectors saw whether the **current** answer was correct before deciding. RQ11 removes this advantage.
- The two methods were not compared at the same honest blocking rate or calibrated in the same way.
- All 22 settings have influenced the design.
- A likelihood-ratio mixture alone performed about as well as the fusion.

**False-alarm guarantee.** With a fixed theoretical threshold, at most 6% of honest 60-turn runs should raise an
alarm if the honest reference is correct. With a reference from the deployment workload, 0.9% did and 0.23 of sleeper
turns passed. With a small pilot reference, 27.7% did, so the guarantee did not apply.

## RQ11. Does the gain remain without the current answer's label?

**Finding:** mostly yes. The gate here uses only the verified outcomes of **earlier** turns.
([details](r10_causal_replay/README.md))

Nominal honest-blocking budget 0.10, mean over 22 settings:

| Method | Sleeper admitted | Low-confidence admitted | Honest blocked |
|---|---:|---:|---:|
| Original TGCC | 0.650 | 0.861 | 0.118 |
| CUSUM on errors | 0.105 | 0.558 | 0.110 |
| Likelihood-ratio mixture | 0.110 | 0.089 | 0.146 |
| Evidence fusion | 0.108 | 0.098 | 0.153 |

- The fusion blocked **15.3%** of honest turns against a budget of 10%, so the budget was not met.
- At a 5% calibration target it blocked 11.1% of honest turns and admitted 12.9% of sleeper turns.
- CUSUM blocks fewer honest turns but misses most low-confidence errors.

## RQ12. Do evidence-based spending limits reduce harm?

**Finding:** a limit on unverified spending caps the damage. Shrinking that limit as suspicion grows has not clearly
improved on a fixed limit. ([details](r11_exposure/README.md))

Each session has a $5,000 cap on confirmed violations plus actions still awaiting verification. Simulated sessions,
10% budget:

| Policy | Violating spend per compromised session | Honest requests deferred | Deferred under honest shift |
|---|---:|---:|---:|
| Audit only | $6,954.50 | 0.0% | 0.0% |
| Fixed limit | $4,526.00 | 1.9% | 6.0% |
| Fixed limit + alarm | $1,452.00 | 4.1% | 38.7% |
| Evidence-based limit + alarm | $1,376.50 | 7.5% | 43.5% |

- Every run with a limit stayed within the cap.
- At the 10% budget, the evidence-based limit saves $75.50 per session but defers more honest requests.
- At the 5% budget, the fixed limit with alarm is better on both: $1,562.50 and 2.5%, against $1,589.00 and 3.0%.
- On the cached retail injection runs, both policies let the same violating spend through for all three models.
- The retail data has only three calibration sessions per model, too few to certify any budget.
- An honest shift in error rate makes alarm-based policies defer many more requests.

---

## What this means for using TGCC

1. Keep the per-layer checks and a deterministic audit. They carry much of the protection.
2. Accumulate evidence across turns instead of relying on a short window. Confirm this on fresh data first.
3. Put a hard limit on unverified actions. A fixed limit with an alarm is the baseline to beat.
4. Build the honest reference from the real workload, not a small pilot.
5. Run the rehearsal test for each model and task before deployment. Qualification is not enough.
6. Expect gating to help a debate only when compromised agents can change its outcome.
7. No measured benefit from adaptive weights or synergy was found.

## Limitations

- Claude Sonnet 4.5 was retired on 2026-11-30, so no new behaviour could be collected from it.
- Phi-4 14B was run with 4-bit weights.
- The debate pattern rests on 8 configurations.
- Attacks are mostly scripted or prompted. Only one simple adaptive attacker was tested (RQ10).
- The improved detectors need verified outcomes. Missing or late labels weaken detection.
- The spending limit was tested in replay and simulation, not in a live system with concurrent requests.
- The improved methods have not been confirmed on a fresh dataset.

## Data

- [`_data/`](_data/): model behaviour used by the experiments.
- [`results/`](results/): Kaggle notebooks and their raw output.
