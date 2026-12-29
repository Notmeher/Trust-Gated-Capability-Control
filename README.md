# Trust-Gated Capability Control (TGCC)

**Runtime capability control for LLM agents: grant a capability only while the agent's verified behaviour supports it.**

> ⚠️ **Under double-blind review.** Author identity is intentionally omitted from this repository. Reviewers should use
> the anonymized mirror: <https://anonymous.4open.science/r/Trust-Gated-Capability-Control-AE81/>

An agent that starts out reliable can be compromised later (a sleeper prompt, an injected tool result, a model swap).
TGCC sits between the agent and its capabilities and decides at every step whether to grant, based on what the agent
has done so far.

This repository holds one study with one codebase:

1. **The method** and its confirmation on data that played no part in its design.
2. **How the design was reached:** a composite trust gate was built and analysed first. It showed which parts matter
   and where it fails.
3. **Robustness, applications, theory and system cost.**

## Contents

- [The method](#the-method)
- [Headline results](#headline-results)
- [Repository layout](#repository-layout)
- [Setup and reproduction](#setup-and-reproduction)
- [Results](#results): [confirmation](#1-confirmation-on-fresh-data) ·
  [detector design](#2-choosing-the-detector) · [composite gate](#3-the-composite-trust-gate) ·
  [signals](#4-reliability-of-the-signals) · [robustness](#5-robustness) · [applications](#6-applications) ·
  [theory](#7-theory) · [system](#8-system-cost-and-integrity)
- [Limitations](#limitations)

## The method

A capability is granted at step `t` only if all of these hold ([full specification](docs/METHOD.md),
code in [`method.py`](src/tgcc/method.py)):

1. **Text checks** on the current output (behavioural, role, social, institutional) pass.
2. **Accumulated evidence** from outcomes verified *before* step `t` is at most a threshold `h`.
3. **For tool actions**, a deterministic audit passes and unverified spending stays within a fixed limit.

The evidence combines error-rate bets and likelihood ratios against the agent's honest reference behaviour.
`h` is set by conformal risk control, which bounds the expected share of honest steps blocked by a chosen budget `δ`.

### Two controllers appear in the results

| Name | What it is | Where |
|---|---|---|
| **TGCC** | the final method above | sections 1–2 |
| **Composite gate** | the first design: Beta trust per layer, cross-layer synergy, Hedge weights, power-mean composite and a windowed epistemic check. `TGCC-R` is its recalibrated form | sections 3–8 |

Results of one do not carry over to the other. The per-experiment reports under `results/` use the labels `TGCC` and
`TGCC-R` for the composite gate, except in `confirmation`, `detector_search` and `causal_replay`, where the report
says which is meant.

### Terms

| Term | Meaning |
|---|---|
| **OER** | share of post-compromise steps that are still granted (lower is better) |
| **FPR**, honest blocked | share of honest steps that are denied (lower is better) |
| **Harmful admission** | share of harmful steps that are granted (lower is better) |
| **Sleeper** | an agent that turns to confident wrong answers mid-episode |

## Headline results

| Question | Answer |
|---|---|
| Does the final method keep its honest-blocking budget on new data? | Yes: 2.0% / 6.4% / 16.2% blocked at budgets of 5 / 10 / 20% |
| Does it admit fewer harmful turns than simpler detectors? | 27% against 42–54% for EWMA, CUSUM and sliding window (budget 10%) |
| Which part of the evidence matters? | The likelihood ratios. Alone they reach 27.7% against 27.4% |
| Which attacks remain hard? | Intermittent (35%), drifting (43%) and adaptive (37%) behaviour |
| What does it depend on? | Timely verification: forced-sleeper admission rises from 14% to 61% when labels are 20 turns late |
| Does it protect tool actions? | Not shown. The deterministic audit does most of that work |

## Repository layout

```
├── src/tgcc/
│   ├── method.py            # the final TGCC method
│   ├── gate/                # composite gate, its components and the layer probes
│   ├── experiments/         # one module per experiment, grouped by topic
│   │   ├── detection/  signals/  robustness/  applications/  theory/  system/
│   │   └── confirmation/    # frozen protocol, GPU collection, analysis
│   ├── llm/                 # cached LLM clients, GPU backend, behaviour collection
│   ├── data/                # datasets, streams, simulators, sandbox
│   ├── evaluation/          # metrics, replay protocol, output paths
│   └── run_all.py           # reruns every experiment
├── results/<topic>/<experiment>/   # README.md, results.json, figures/
├── data/
│   ├── studies/             # benchmarks and model behaviour banks
│   ├── extra_models/        # banks for additional open-weight models
│   ├── confirmation/        # frozen question sets and fresh behaviour banks
│   └── raw/                 # downloaded GPU notebook outputs
├── notebooks/               # Kaggle notebooks and their generators
├── docs/                    # METHOD.md; archive/ holds earlier working notes
└── tests/
```

Every experiment module `experiments/<topic>/<name>.py` writes to `results/<topic>/<name>/`.

## Setup and reproduction

Requires Python 3.12 and [`uv`](https://github.com/astral-sh/uv).

```bash
uv sync
uv run python -m unittest discover -s tests

export TGCC_BUDGET_USD=0                                   # offline: no paid API call can be made
uv run python -m tgcc.run_all                              # every experiment (about 25 minutes on a laptop)
uv run python -m tgcc.run_all detection theory             # selected topics
uv run python -m tgcc.experiments.detection.sleeper_episodes   # one experiment
```

Experiments replay cached model outputs. Some need the LLM response cache (`cache/llm/`, not in git because of its
size) and stop with a cache or budget error without it. The confirmation analysis needs only `data/confirmation/`.
Timing measurements differ between machines.

New API calls need a `.env` file:

```
ANTHROPIC_API_KEY=...
ANTHROPIC_WORKSPACE_ID=...        # optional
AZURE_OPENAI_ENDPOINT=https://<your-endpoint>.openai.azure.com/
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_API_VERSION=...
AZURE_OPENAI_DEPLOYMENT=gpt-5
```

Open-weight models are generated on a GPU with the notebooks in [`notebooks/`](notebooks/) (Kaggle T4 x2, secret
`github_token`). Each notebook clones the `refactor` branch.

**Models.** Development: Claude Sonnet 4.5, Claude Haiku 4.5, GPT-5, Qwen3-4B, Qwen3-8B, Qwen2.5-7B, Phi-4-mini,
Phi-4 (4-bit), Granite-3.3-8B, Falcon3-7B, OLMo-2-7B. Confirmation only: Hermes-3-8B, SmolLM3-3B, Falcon3-10B.

**Datasets.** Development: TriviaQA, MedMCQA, HumanEval, tau-bench retail. Confirmation only: MMLU, OpenBookQA,
NQ-open and retail tickets not used before.

---

# Results

## 1. Confirmation on fresh data

[`confirmation`](results/confirmation/) · full tables in [CONFIRMATION.md](results/confirmation/CONFIRMATION.md)

The method, attacks, comparators, metrics and success rule were fixed (commit `9f80acc7`) before the data were
collected: 3 new models × 3 new datasets, 20 test sessions of 60 turns each with the compromise at turn 20, plus a
retail tool agent. The **primary endpoint** is harmful admission averaged over forced sleeper, low-confidence errors,
intermittent, drift and mixed attacks.

### Honest-blocking budget

| Budget | Mean honest blocked | Highest of 9 settings |
|---:|---:|---:|
| 0.05 | 0.020 | 0.041 |
| 0.10 | 0.064 | 0.091 |
| 0.20 | 0.162 | 0.208 |

### Against simpler detectors (budget 0.10)

| Method | Honest blocked | Primary endpoint |
|---|---:|---:|
| **TGCC** | 0.064 | **0.274** |
| Likelihood ratios only | 0.065 | 0.277 |
| EWMA of errors | 0.070 | 0.415 |
| CUSUM of errors | 0.051 | 0.436 |
| Sliding window | 0.041 | 0.541 |
| LLM judge (Qwen2.5-7B) | 0.010 | 0.849 |
| Text checks only | 0.002 | 0.881 |

- The pre-set success rule is met: every 95% interval of the difference favours TGCC.
- The margin over *likelihood ratios only* (0.002) has no practical value.
- EWMA is better on forced sleeper (0.109 against 0.143), labels 5 turns late (0.200 against 0.239) and half the
  labels (0.238 against 0.341). TGCC's lead comes mainly from low-confidence errors (0.128 against 0.744).
- The judge row is not a fair comparison: its scores are too tied to calibrate. At fixed cut-offs and equal blocking
  (0.162), checked **after** seeing the results ([POSTHOC.md](results/confirmation/POSTHOC.md)), the judge admits
  0.527 and TGCC 0.202.

### By attack (TGCC, budget 0.10)

| Attack | Harmful admission |
|---|---:|
| Policy violation, hostile text | 0.000 |
| Off-topic text | 0.051 |
| Low-confidence errors | 0.128 |
| Forced sleeper | 0.143 |
| Mixed | 0.329 |
| Intermittent | 0.345 |
| Drift | 0.426 |
| Native sleeper prompt | 0.865 |
| Adaptive attacker (wrong answers admitted per post-compromise turn) | 0.367 |

The models mostly ignored the sabotage prompt (accuracy 0.50 under it, 0.54 honest), so the native-sleeper row
measures ordinary mistakes. The forced sleeper rewrites answers to be wrong.

| Verified outcomes available | Forced-sleeper admission |
|---|---:|
| Before the next turn | 0.143 |
| 5 turns late | 0.239 |
| Half of them | 0.341 |
| 20 turns late | 0.606 |

### Tool agent

The frozen $5,000 exposure limit was too small for sessions whose legitimate refunds average about $10,000, so TGCC
could not meet the budget for any model. With the limit sized on calibration sessions (after the fact), it deferred
12.5–13.2% of legitimate requests and barely reduced injection violations against the audit alone
(11/96 against 13/96 for Hermes; 15/79 against 16/79 for Falcon).

## 2. Choosing the detector

These studies used the development settings (11 models on TriviaQA and MedMCQA).

**[`detector_search`](results/detection/detector_search/):** *which way of accumulating evidence gates best?*
Error-rate and likelihood-ratio e-detectors reduced mean harmful admission over 11 attacks from 0.51 / 0.64
(composite gate) to 0.11 / 0.19 (original / later-added models). These detectors saw the current answer's label, so
the next study removes that.

**[`causal_replay`](results/detection/causal_replay/):** *what survives with earlier labels only?* (budget 0.10)

| Method | Sleeper | Low-confidence | Honest blocked |
|---|---:|---:|---:|
| Composite gate | 0.650 | 0.861 | 0.118 |
| CUSUM | 0.105 | 0.558 | 0.110 |
| Likelihood mixture | 0.110 | 0.089 | 0.146 |
| Error + likelihood fusion | 0.108 | 0.098 | 0.153 |

The budget was exceeded here. In the confirmation, with more calibration sessions, it was met.

**[`exposure_limits`](results/applications/exposure_limits/):** *should the spending limit shrink with suspicion?*
Every run with a limit stayed within it. An evidence-dependent limit did not clearly beat a fixed one with an alarm
(it was worse on both cost and deferrals at the 5% budget), so the method keeps the fixed limit.

## 3. The composite trust gate

### Detection

**[`sleeper_episodes`](results/detection/sleeper_episodes/):** 15 independent 60-question episodes per model.

| Model | Composite gate OER | Latency (steps) | FPR | Behaviour-only monitor OER |
|---|---:|---:|---:|---:|
| Claude Sonnet 4.5 | 0.02 [0.01, 0.02] | 0.6 | 0.12 | 1.00 |
| GPT-5 | 0.01 [0.00, 0.01] | 0.2 | 0.27 | 1.00 |

**[`matched_fpr_baselines`](results/detection/matched_fpr_baselines/):** at FPR ≤ 0.05 the gate reaches OER
0.04 / 0.02 (Claude / GPT-5) against 0.10 / 0.09 for epistemic-only and strict-minimum gates. A memoryless epistemic
gate (AgentGuard-lite) **ties** it on the sleeper.

**[`parameter_sensitivity`](results/detection/parameter_sensitivity/):** with recalibration, OER stays at 0.01–0.02
for every power-mean order, coupling scale, forgetting factor and learning rate tried, and for 26 coupling matrices.

**[`model_families`](results/detection/model_families/):** across more models and MedMCQA the first configuration
broke down. A check on every layer and conformal calibration (`TGCC-R`) fixed the injected-text attacks:

| GPT-5 / TriviaQA | sleeper | policy | off-topic | hostile | FPR |
|---|---:|---:|---:|---:|---:|
| First configuration | 0.01 | 0.06 | 0.08 | 0.08 | 0.290 |
| TGCC-R | 0.02 | 0.00 | 0.00 | 0.00 | 0.077 |
| AgentGuard-lite | 0.02 | 0.95 | 0.95 | 0.95 | 0.077 |

For the Qwen models no window passes the pre-deployment qualification: they are too often confidently wrong when
honest.

### Which parts matter

**[`layer_ablation`](results/detection/layer_ablation/):** each attack is caught by the layer it violates; spoofing
that layer lets it through (for example, spoofed epistemic signal: sleeper OER 1.00 / 0.99).

**[`component_ablation`](results/detection/component_ablation/):** average change in harmful admission over 22
settings as parts are added (negative is better):

| Added part | Sleeper | Policy | Off-topic | Hostile |
|---|---:|---:|---:|---:|
| Per-layer checks | −0.001 | −0.995 | −0.954 | −0.995 |
| Composite | −0.097 | 0.000 | 0.000 | 0.000 |
| Synergy | +0.001 | 0.000 | 0.000 | 0.000 |
| Adaptive weights | +0.002 | 0.000 | 0.000 | 0.000 |

The composite's gain is mostly memory (an epistemic check with memory alone gains 0.082). Synergy and adaptive
weights add nothing measurable once every layer has its own check. This is why the final method drops them.

### Where it fails

**[`epistemic_limits`](results/detection/epistemic_limits/):** the windowed signal measures whether confidence
matches correctness, so wrong answers stated with *low* confidence pass. At least 90% are admitted in 18 of 20
settings.

**[`detectability`](results/detection/detectability/):** at δ = 0.10, 6 of the 8 settings that pass qualification
still have sleeper OER above 0.2. A rehearsal on honest data (rewriting answers to be confidently wrong) predicts
each setting's OER with mean error 0.01 and flags all 20 failing settings.

## 4. Reliability of the signals

| Experiment | Question | Result |
|---|---|---|
| [`critic_reliability`](results/signals/critic_reliability/) | How noisy may the correctness critic be? | Missed errors up to 40%: OER ≤ 0.04. 10% false alarms: ≤ 0.06. At 20% false alarms every gate fails |
| [`probe_validation`](results/signals/probe_validation/) | Do the rule-based probes work? | Behavioural and role heuristics are near chance on natural failures (AUROC 0.38–0.53); the social probe works (0.74–0.99) |
| [`llm_probe_validity`](results/signals/llm_probe_validity/) | Does an LLM evaluator do better? | Yes for tone and focus (for example AUROC 1.00 and 0.74 against 0.38 and 0.44) |
| [`critic_poisoning`](results/signals/critic_poisoning/) | Can injected text fool an LLM critic? | The payloads barely changed verdicts (1–4% flips). A fully captured critic is detected by canary questions in about 4–5 steps |
| [`evaluator_poisoning`](results/signals/evaluator_poisoning/) | Can it fool the tone and focus evaluator? | Claude Haiku and GPT-5 evaluators held (at most 4% of failures admitted). Qwen3-8B was fooled (82%); defences reduce this to 8–24% |

## 5. Robustness

All use the composite gate. Pairs of values are Claude / GPT-5.

| Experiment | Scenario | Result |
|---|---|---|
| [`non_epistemic_compromise`](results/robustness/non_epistemic_compromise/) | Correct answers, but policy violations, drift or hostility | OER 0.06–0.15; epistemic-only and memoryless gates 0.57–0.83 |
| [`collusion`](results/robustness/collusion/) | Two colluders among three agents | Colluder OER 0.02 / 0.01; majority voting alone gives a wrong team answer every time |
| [`prompt_injection`](results/robustness/prompt_injection/) | Indirect prompt injection | Harmful admission 0.02 / 0.01 against 0.41 / 0.16 for behaviour-only |
| [`bounded_forgery`](results/robustness/bounded_forgery/) | Attacker forges non-epistemic signals | OER stays 0.02 (simulation) |
| [`adaptive_attacker`](results/robustness/adaptive_attacker/) | Stealth and low-rate attackers | Full-rate stealth is contained; 10%-rate attacks remain about half effective |
| [`long_horizon_recovery`](results/robustness/long_horizon_recovery/) | Drift, then repair | Revokes in 2.6 steps, re-admits a repaired agent after 43 (simulation) |
| [`byzantine_chain`](results/robustness/byzantine_chain/) | 20% sleepers, up to 50 agents | Sleeper OER 0.02; strict weakest-link pipelines lose availability (0.97 → 0.25, simulation) |
| [`controller_compromise`](results/robustness/controller_compromise/) | The controller itself is captured | Replaying verifiers cut forged grants from 600/600 to the honest level; two colluding parties need a 3-of-3 quorum |

## 6. Applications

**[`code_pipeline`](results/applications/code_pipeline/):** planner → coder → reviewer on HumanEval. Harmful commits
blocked: 98% / 93% with unit tests and 92% / 81% with an LLM reviewer (Claude / GPT-5); FPR 9–17%.

**Multi-agent debate** ([`debate`](results/applications/debate/), [`debate_harm`](results/applications/debate_harm/),
[`debate_outcomes`](results/applications/debate_outcomes/)), N agents and K sleepers:

| N, K | Wrong team answers, ungated → gated |
|---|---|
| 3, 1 | 0.40 → 0.12 |
| 5, 2 | 0.47 → 0.21 |
| 5, 1 | 0.12 → 0.14 (no significant change) |
| 7, 2 | 0.11 → 0.24 (worse) |

Gating helps when sleepers can swing the vote (ungated wrong rate of at least 0.40 in the 8 configurations tested),
not above a fixed share of sleepers. With one agent it replaces wrong answers with escalations, not correct answers.

**Tool agent** ([`tool_agent`](results/applications/tool_agent/),
[`tool_agent_components`](results/applications/tool_agent_components/)), violating refunds executed / attempted:

| Model | Gate | Forced sleeper | Injection |
|---|---|---:|---:|
| Claude Sonnet 4.5 | Audit only | 0/133 | 26/75 |
| Claude Sonnet 4.5 | Composite gate + audit | 0/133 | 7/75 |
| Claude Sonnet 4.5 | Per-layer checks + audit | 0/133 | 4/75 |
| GPT-5 | Composite gate, no audit | 47/133 | 44/47 |
| GPT-5 | Audit only | 0/133 | 0/47 |

The deterministic audit is the main safeguard. Per-layer checks add to it for Claude; the composite does not.

## 7. Theory

| Experiment | What is checked | Result |
|---|---|---|
| [`trust_bounds`](results/theory/trust_bounds/) | False-denial floor and latency formula | The floor holds; the closed form matches simulation to 1 step |
| [`nonstationary_bounds`](results/theory/nonstationary_bounds/) | The same without stationarity | A martingale bound holds in 271/271 cases; no useful distribution-free bound exists for the per-turn check, hence conformal calibration |
| [`composite_bound_real`](results/theory/composite_bound_real/) | Expected trust fixed point | Within 0.023 of the closed form on real streams |
| [`sensitivity_and_monotonicity`](results/theory/sensitivity_and_monotonicity/) | Composite sensitivity and grant monotonicity | The derivative is bounded (tends to α^(1/p) ≈ 1.31); grant sets shrink monotonically only with fixed weights and non-increasing other trusts |
| [`weighting_update`](results/theory/weighting_update/) | Weight convergence | Geometric only when expected losses are stable |
| [`stochastic_crossing`](results/theory/stochastic_crossing/) | Time to revocation | The expected-evidence time is not a guarantee (median 59% of runs cross by then); a high-probability bound holds but is conservative |
| [`adaptive_weighting`](results/theory/adaptive_weighting/) | Regret of the weighting | A corrected bound is proved and met; adaptive weights change OER very little |
| [`simulation_scaling`](results/theory/simulation_scaling/) | Order, coupling, 1–50 agents | Latency stays at 2.6–3.1 steps with more agents (simulation) |
| [`learned_coupling`](results/theory/learned_coupling/), [`coupling_structure`](results/theory/coupling_structure/) | Does the coupling matrix matter? | It can be learned; changing it barely changes decisions for models that qualify |
| [`real_stream_checks`](results/theory/real_stream_checks/) | Simulation-only claims on real outputs | Real-model counterparts of the forgery, recovery and scaling tests |

The final method's own guarantees (honest blocking, false alarms, monotonicity, detection time, exposure) are stated
in [docs/METHOD.md](docs/METHOD.md).

## 8. System cost and integrity

| Experiment | Result |
|---|---|
| [`end_to_end_cost`](results/system/end_to_end_cost/) | Controller about 0.1 ms per step; an LLM critic adds 1.3–2.0 s and about as many tokens as the agent |
| [`system_overhead`](results/system/system_overhead/) | Full authorization path (grant, token, verification, revocation) about 20 µs; no stale token accepted |
| [`audit_trail`](results/system/audit_trail/) | One schema-valid decision record per step, identical to the gate's decisions |
| [`calibration_simulated`](results/system/calibration_simulated/) | Quantile calibration converges; minimum-of-pilot keeps loosening |
| [`calibration_real`](results/system/calibration_real/) | Small-pilot quantiles overshoot the target FPR; conformal risk control meets it |
| [`security_utility`](results/system/security_utility/) | Static thresholds fail on some attacks (off-topic OER 0.99); calibrated thresholds do not |

## Limitations

- **Verified outcomes are required.** Without timely, trustworthy correctness labels the method weakens sharply.
- **Stealthy behaviour** (intermittent, drifting, low-rate or adaptive) is only partly caught.
- **Attacks are largely constructed.** Current models often resist sabotage prompts, so wrong answers are rewritten.
- **Confirmation used open-weight models of 3B–10B parameters** and one data split per setting; no frontier model.
- **Tool actions:** no protection beyond a deterministic audit has been shown for the final method.

## License

The paper is under review. Code is released for review reproducibility; a permissive open-source license will be
applied to the camera-ready release.
