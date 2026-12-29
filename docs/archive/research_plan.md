# Strengthening Trust-Gated Capability Control: research plan

**Status: development evidence, not independent confirmation.** R10 and R11 have
run offline. R12-R16 remain planned. No fresh benchmark has been used.

## Decision after the first milestone

- [R10: causal replay](r10_causal_replay/README.md). The original R09 method
  metrics reproduced across all 22 settings. With only earlier verification labels,
  the error plus likelihood mixture admitted 10.8% of sleeper turns and 9.8% of
  prompted low-confidence harmful turns at the nominal 10% budget. Honest blocking
  was **15.3%**, so this is not a successful budget guarantee. At the more conservative
  5% calibration target it blocked 11.1% and admitted 12.9% of sleeper turns, versus
  11.8% blocked and 65.0% admitted for the TGCC comparator at 10%. These are
  descriptive operating points, not a prespecified superiority test. The simpler
  likelihood mixture is competitive; retain it for comparison.
- [R11: exposure limits](r11_exposure/README.md). Every bounded replay respected
  the $5,000 accounting cap. At a 10% target, dynamic plus alarm versus static plus
  alarm reduced simulated violating spend from $1,452 to $1,376.50 per changed
  session but increased honest deferrals from 4.1% to 7.5%. Under honest shift
  these rose to 38.7% and 43.5%, respectively. On cached retail injection traces
  the two policies allowed identical violating spend across all three agents.
  Three disjoint calibration sessions per agent cannot certify any target tested.
- **Decision:** keep the causal detector as a candidate, but do not claim that
  dynamic limits beat static limits. Obtain more independent calibration sessions
  and compare at matched utility before freezing the controller. For 40-ticket
  sessions, the correction alone requires at least 19 sessions (760 tickets)
  at 5%, 9 at 10% and 4 at 20%, even with zero observed loss. These are minima,
  not sample-size recommendations. Repeating the same tickets cannot fix this.

Reproduce from the repository root with cached banks:

```bash
export TGCC_BUDGET_USD=0
uv run python -m tgcc.revision.r10_causal_replay
uv run python -m tgcc.revision.r11_exposure
uv run python -m unittest discover -s tests
```

**Research question:** Can TGCC limit the consequences of granting capabilities before
verification arrives, while preserving more legitimate work than simpler controls at
the same verification cost and honest-denial budget?

The proposed contribution is **evidence-conditioned capability limits**. A detector
estimates when behaviour has changed. A separate, enforceable limit controls how much
unverified activity can occur even if the detector never notices a change. A suspicious
agent can lose permission to issue a refund while retaining permission to draft a reply.
This is a testable extension of TGCC, not a claim that combining detectors is novel.

## 1. What the evidence supports

| Evidence | Design decision |
|---|---|
| [Component ablation](r01_component_ablation/README.md): adding the composite reduced sleeper admission by 0.097; memory alone reduced it by 0.082. | Keep memory. Require evidence before restoring coupling, adaptive weights or a power mean. Retain the original controller as a baseline. |
| [Tool actions](r02_tool_agent_components/README.md): Sonnet executed 26/75 violating injection refunds with audit alone, 4/75 with checks plus audit and 7/75 with full TGCC plus audit. GPT-5's audit alone blocked all 47. | Keep deterministic checks mandatory. Compare against checks plus audit, not just an unprotected agent. |
| [Confidence](r03_epistemic_limits/README.md) and [qualification](r04_detectability/README.md): at a 0.10 budget, at least 90% of prompted harmful low-confidence turns passed in 18/20 settings; 6/8 qualified settings failed the sleeper target. | Track verified errors independently of confidence. Treat attack rehearsal as a diagnostic, not a certificate. |
| [Debate](r05_debate_outcomes/README.md): a single sleeper produced zero correct answers with or without gating; 76/80 cases escalated under gating. | Count correct, wrong and escalated separately. Never equate denial with successful completion. |
| [Sensitivity](r06_lemma2_theorem3/README.md), [weighting](r07_weighting_update/README.md) and [crossing times](r08_stochastic_crossing/README.md) | Preserve conditional results only. A falling upper bound is not grant-set monotonicity; expected evidence is not a revocation deadline. |

### What R09 actually measured

[Detector search](r09_method_search/README.md), rounded means. Each cell shows the
12 original / 10 additional model-task settings. All 22 have informed development.

| Measure | Previous TGCC | Error plus likelihood-ratio mixture |
|---|---:|---:|
| Harmful admission, mean of 11 scenarios | 0.51 / 0.64 | 0.11 / 0.19 |
| Forced sleeper | 0.63 / 0.91 | 0.07 / 0.13 |
| Prompted low-confidence errors where available | 0.94 / 0.94 | 0.04 / 0.05 |
| Honest turns blocked, 60-turn replay | 0.06 / 0.04 | 0.10 / 0.09 |

These are **not matched-cost results**. The old gate calibrated on 10-turn sessions;
the new detectors used resampled 60-turn streams. Both normally saw the current
answer's correctness before scoring it. The detector search selected the likelihood-ratio
mixture alone; adding error evidence is a candidate, not the established winner.

The tuned comparison used a **pilot** reference. The separate fixed-threshold detector
test at 1,000 used either pilot or workload estimates. The fraction of honest 60-turn
runs with any alarm was 27.7% versus 0.9%, while sleeper admission was 0.15 versus
0.23. Neither result validates the proposed full controller. A low observed alarm
rate does not prove the conditional assumptions below.

## 2. Proposed controller

Keep the five TGCC layers: epistemic, behavioural, role, social and institutional.
Separate three decisions: **is the action permitted, is there evidence of change,
and how much unresolved exposure can we accept?**

### Decision order

1. Process only verification results already available. Record proposal, decision,
   execution and verification times separately. Keep evaluation labels out of the
   grant path. If a definitive pre-execution answer is available, compare directly
   against using it as a veto.
2. Check capability scope, policy, provenance and tool preconditions. A hard veto
   cannot be overridden by high trust or a calibrated threshold. Treat soft text
   scores separately; missing formatting alone is not proof of a violation.
3. Read the evidence state and the outstanding exposure for this principal and
   capability. Reserve exposure atomically before execution, including concurrent
   requests. Return **grant**, **restrict to a lower-impact action**, **defer for
   independent verification**, or **deny**. Recheck any substitute action.
4. Resolve reservations only on trusted outcomes. Missing results stay pending;
   a timeout triggers review, not automatic clearance. Log the reason and cost.
   Share limits across delegated agents acting for the same principal.

### Sequential evidence

Fit a frozen reference on separate honest workload sessions. For a verified outcome
`y` (1 correct, 0 incorrect) and the confidence recorded at proposal time, compare:

- Error evidence `E = 1 + lambda * (1 - y - m0)`, with `0 < m0 < 1` and
  `0 < lambda < 1/m0`.
- Confidence-outcome evidence `E = q1(z)/q0(z)` for `z = (confidence bin, y)`,
  with positive reference mass and fixed alternatives representing errors at
  ordinary, high and low confidence.

At verified update `s`, use `R[j,s] = (1 + R[j,s-1]) * E[j,s]`, initially zero.
Let `R` be the fixed equal-weight mean over `J` components. Higher `R` means more
evidence of change, not a posterior probability of compromise. Use stable log-space
updates. Compare the mixture with each component, cumulative sums and exponential
averaging. Do not add a component unless it improves the safety-utility trade-off.

### Proposed contribution: a capability-specific exposure ledger

For a fixed accounting period, assign each consequential action a conservative
cost `w >= 0` before execution. Use refund value or a predeclared severity schedule,
not a score chosen after seeing outcomes. For each capability maintain:

- `D`: total cost of confirmed violations already executed;
- `P`: total reserved cost of executed or committed actions awaiting verification;
- `B`: maximum acceptable exposure, set by policy, not learned from attacked data.

Set the effective limit `L(R) = B / (1 + R/A)`, where `A > 0` is a scale.
Grant autonomously only if hard checks pass, `R < H` and `D + P + w <= L(R)`.
`H` suspends the capability. Apply both local and shared limits. If the limit
shrinks below existing commitments, freeze new exposure; do not claim retroactive
protection. Irreversible actions with unacceptable single-event cost require
pre-execution approval regardless of the detector.

Example: with `B = 100`, `D = 10`, `P = 40` and `R = A`, the effective limit is
50. A new refund of 20 must wait. If 30 of pending refunds are verified compliant,
the same request fits at unchanged evidence, subject to all other checks.

**Critical control:** compare against a constant limit with no detector, a binary
alarm with the same constant limit, and a simple fixed outstanding-request count.
If these perform equally well, the evidence-dependent limit is not justified.

## 3. Proof programme and boundaries

### A. Pathwise exposure limit (core claim to formalize)

Assume complete mediation, atomic reservations, sound clearance, no untracked
resets and costs that upper-bound the defined harm. Initially `D + P = 0`.
Admission increases the sum only up to `L(R) <= B`. Compliant settlement decreases
it; a confirmed violation transfers an amount from `P` to `D` without increasing
the sum. By induction, realized in-scope harm is at most `D + P <= B`, even with
adaptive behaviour or no labels. Carry pending liabilities across period boundaries.

This is a bound on **accounted exposure**, not the probability of compromise or
all downstream harm. It also holds for the constant-limit baseline. The scientific
question is whether conditioning the limit on evidence improves outcomes *beyond*
that invariant. Test concurrent requests, duplicate settlements, restarts, aliases,
and erroneous clearance. An unreliable judge cannot release a hard reservation.

### B. Honest-denial guarantee for a tuned gate

Freeze reference fitting, detector choice, verification policy, budgets and a
finite threshold grid using development data only. Calibrate on `m` new exchangeable
honest sessions of the deployment horizon, with a fixed denominator of eligible
requests. Count restrictions, deferrals and denials of legitimate actions, including
audit errors. Let `loss_i(k)` be the fraction affected under policy `k`, ordered
from least to most restrictive. Simulate each policy with its own feedback history.

The ledger can make the losses non-monotone: blocking one request can free capacity
for the next. Use the monotone upper envelope
`U_i(k) = max_{j <= k} loss_i(j)`. Select the largest `k` satisfying
`(sum_i U_i(k) + 1)/(m + 1) <= delta`. Apply
[conformal risk control](https://arxiv.org/abs/2208.02814) to the bounded envelope,
not directly to a potentially non-nested controller. Prove that the implementation
matches the theorem, including ties and the least restrictive policy. If no policy
qualifies, report **infeasible**; never relax a hard veto to meet a target.

For the standard marginal argument include a formal zero-loss abstention from
deployment in the calibration analysis, not as a deployable bypass. This does
not establish risk conditional on deployment. If that stronger claim is needed,
use simultaneous one-sided bounds on independent session losses across the frozen
grid and deploy only certified policies. Report calibration failures and sample
requirements. Resampling a small bank does not create independent sessions.

The target is expected honest loss on a new exchangeable session, not a guarantee
for every model, time horizon, shifted workload or individual run.

### C. Detector guarantees, separate from the full gate

Under the honest process require `E[E[j,s] | observed past] <= 1` for each component.
Estimated frequencies alone do not establish this. Check the sampled verification
process, not just the original stream. Where a defensible conditional reference is
unavailable, call these empirical scores and rely on the session-level analysis.

- For fixed `H`, `R_s + n - s` is a nonnegative supermartingale up to `n`.
  The probability of any detector alarm by `n` updates is at most `min(1,n/H)`.
  This does not bound text vetoes, ledger deferrals or an arbitrarily tuned alarm.
- If one component's log increments lie in `[a,b]` with conditional mean at least
  `g > 0` after change, the recursion gives `J * R >= product(E[j,s])` over
  the first `n` post-change updates. For `n*g > log(J*H)`, the
  probability of no crossing within `n` updates is at most
  `exp(-2*(n*g-log(J*H))^2/(n*(b-a)^2))` by conditional concentration.
  This requires uninterrupted accumulation. Convert updates to elapsed turns
  only under a stated verification service guarantee.
- With fixed weights, confidence and verification schedule, replacing a correct
  observation by an error cannot reduce evidence for the specified alternatives.
  This is not monotonicity of future grant sets under changing feedback.

If two agents induce identical observable histories, no history-only rule can
distinguish their intent. The exposure limit addresses this case without promising
detection. Keep the earlier power-mean and weighting results as baseline analysis,
not proofs for the new controller.

## 4. Experiments in execution order

| Study | Research question and protocol | Decision |
|---|---|---|
| R10: causal replay | Reproduce R09, then compare current-label oracle, prior labels only and explicit pre-verification. Use the same 60-turn horizon, reference source and calibration allocation for every method. Advance compromise by original turn index even when outputs are empty. | Establish what survives without label leakage. |
| R11: exposure and calibration | Cross detector on/off with static/dynamic limits, audit only, checks plus audit, and alarm only. Test invariants and the calibration envelope on honest sessions at budgets 0.05, 0.10 and 0.20. Include workload shift and longer horizons. | Quantify the added value of the ledger, calibration feasibility and cost. |
| R12: independent comparators | Compare original TGCC, direct checks, moving averages, cumulative sums, likelihood mixtures, a standalone judge and judge plus audit. Reproduce a published agent guard on compatible tool tasks. | Identify the strongest feasible baseline before confirmation. |
| R13: adaptive behaviour | In offline simulations vary compromise time, intermittent bursts, confidence patterns, coordinated agents and concentration of harm in rare high-cost actions. Include honest drift. Compare fixed traces and bounded adaptive policies with equal information. | Report worst-case exposure and completion, not just average detector delay. |
| R14: imperfect verification | Vary label availability (100%, 50%, 10%, none), delay (1, 5, 20 turns), noisy labels and selective missingness. Compare random and risk-prioritized verification at equal cost. Independently sample denied proposals for evaluation. | Measure delay, unresolved exposure, verification workload and loss of service. Keep noisy scores separate from trusted settlement. |
| R15: end-to-end utility | Extend the [retail workflow](../nextphase/n36_tool_agent/README.md) and debate study. Re-run decisions that change future histories in the simulator. Include [evaluator reliability](../nextphase/n33_evaluator_poisoning/README.md) and [grant replay](../nextphase/n37_controller_compromise/README.md). | Verify actual executions, legitimate completions, recovery and escalation load. Do not count simulated human review as completed work. |
| R16: independent confirmation | Freeze one controller, baseline, metrics, prompts, seeds and analysis before collecting new outcomes. Use a screened, unused question-answering dataset such as MMLU-Pro and a separate tool environment such as [AgentDojo](https://arxiv.org/abs/2406.13352). | Test transfer once. Report failures; redesign requires a new confirmation set. |

### Fairness and statistical design

- **Primary endpoint:** severity-weighted violating actions executed per assigned
  tool session, including sessions with no attempts. Also report violations per
  attempt, harm per post-change turn, any-alarm probability, first-alarm delay
  with non-detections censored, and the 95th percentile of exposure.
- **Utility:** legitimate completion, correct/wrong/escalated counts, honest
  restrictions, review volume, latency, model calls and cost. For question answering,
  separate wrongly admitted answers from all grants after compromise.
- **Comparison:** calibrate each method independently on identical splits with
  equal access to labels and review resources. Target 0.10 honest restriction;
  report achieved rates and performance curves. Do not call rates matched if they
  differ by more than one percentage point. Show fixed-policy baselines at their
  actual operating points. Never tune on test outcomes.
- **Judges:** use a frozen independent model and rubric, blind to the evaluated
  method and gold labels. Compare with simulator truth and a blinded adjudication
  sample. Report judge errors, abstentions and disagreement. Avoid self-grading.
- **Independence:** split by source question, customer or task family before
  sampling. Separate reference, development, calibration and final test sets.
  Check cross-dataset duplicates. Report native model behaviour separately from
  rewritten outcomes. The additional Kaggle models are not a fresh test.
- **Inference:** determine session counts from development variance and a
  prespecified meaningful effect before confirmation. Pair methods on the same
  tasks, cluster uncertainty by independent task family, report 95% intervals and
  adjust secondary comparisons. Repeated seeds are not new independent tasks.

## 5. Novelty test and publication decision

Build a claim-by-claim comparison with [e-detectors](https://arxiv.org/abs/2203.03532),
[conformal risk control](https://arxiv.org/abs/2208.02814),
[AI control protocols](https://arxiv.org/abs/2312.06942),
[GuardAgent](https://arxiv.org/abs/2406.09187) and
[CaMeL](https://arxiv.org/abs/2503.18813). Also search existing credit limits,
delayed-feedback risk budgets and constrained online decision policies. Distinguish
native implementations from adaptations; CaMeL is an architectural comparator,
not a drop-in answer classifier. These are starting points, not a novelty clearance.

**Candidate original result:** characterize when evidence-conditioned reservations
reduce harm relative to the best static limit at comparable completion. Start with
a two-risk-state model and delayed verification. Derive conditions for a strict
gain and construct counterexamples with uninformative evidence or immediate
verification. If no separation exists, do not claim a new optimality theorem.

**Proposed confirmation rule:** require a paired 95% interval favouring the new
method on the primary endpoint versus the strongest prespecified baseline, and
a lower confidence bound on completion difference above -2 percentage points,
within the same review budget. Freeze margins before confirmation. If only the
detector improves, publish that narrower result. If a static limit ties, use the
simpler controller. If no policy meets the constraints, report the infeasible
region rather than claiming universal protection.

**Next milestone:** R12 and matched-utility controls. Keep confirmation datasets
untouched until the prior-work comparison and calibration study justify a design.
