# Revision experiments (second-round IEEE OJCS reviews)

Code: `src/tgcc/revision/`. Results: one folder per experiment here (`results.json`, `README.md`, `figures/`).
Data: the `nextphase` banks plus `revision/_data/` (new model behaviour). The `nextphase` results are unchanged.

## Comment -> experiment

| Comment | Experiment | What it tests |
|---|---|---|
| R1-1 incremental benefit | `r01_component_ablation` | Ladder probe -> per-layer checks -> +composite -> +synergy -> +weights, standard and compound attacks; memory-only control; calibration-source reconciliation |
| R1-1 (Table 5 audits) | `r02_tool_agent_components` | Tool agent: audit alone vs per-layer checks vs composite, same episodes |
| R1-2 epistemic signal | `r03_epistemic_limits` | Low-confidence errors (rewritten and real prompted behaviour); accuracy conjunct |
| R1-2 qualification | `r04_detectability` | Qualification vs actual detection; rehearsal test on honest data; pilot source |
| R1-3 debate | `r05_debate_outcomes` | Correct / wrong / escalated per configuration; when gating helps |
| R1-4 Lemma 2, Theorem 3 | `r06_lemma2_theorem3` | Derivative limit; counterexamples to monotone grant sets |
| R1-5 Proposition 4, Eq. (8) | `r07_weighting_update` | Eq. (8) implemented; grant differences; Lemma 3; corrected Proposition 4 |
| R1-6 Theorem 6, Corollary 1 | `r08_stochastic_crossing` | Actual vs expected-evidence crossing; high-probability bound for drifting means |

## Findings (22 model-dataset settings, delta = 0.10 unless stated)

* **R1-1:** per-layer checks do almost all the work on policy / off-topic / hostile attacks. The composite cuts
  sleeper, intermittent and drift admission by about 0.10 on average, but a Beta-smoothed epistemic check without
  the composite gets 0.08 of that: it is mainly memory. Synergy and adaptive weights add nothing measurable.
  Exception: OLMo-2 on TriviaQA omits the `Answer:` line in about 7% of honest turns, so the role check cannot
  separate off-topic text (it admits 91%).
  On the tool agent the composite adds nothing: per-layer checks + audit let 4/75 Sonnet injection refunds through,
  TGCC + audit 7/75.
* **R1-1 reconciliation:** the Section IX-G result (no composite -> sleeper OER 1.00 on MedMCQA) holds when
  thresholds are calibrated on the small pilot, not when calibrated on deployment sessions (Table 4).
* **R1-2:** TGCC admits at least 90% of prompted low-confidence harmful turns in 18 of 20 settings. Granite and
  Phi-4-mini largely ignore the low-confidence sabotage prompt, so read their prompted numbers with care. A
  windowed-accuracy conjunct helps only where honest accuracy is high. 8 settings pass qualification, but 6 of them
  still have sleeper OER > 0.2. A rehearsal on honest data predicts each setting's sleeper OER (mean error 0.01) and
  flags all 20 failing settings; it only covers confident-wrong sleepers.
* **R1-3:** gating helps when the sleepers actually swing the vote (ungated wrong rate >= 0.40), not at a fixed
  sleeper share. N=1 gives no utility gain (0 correct answers in both arms).
* **R1-4:** the reviewer is right on both. The derivative tends to alpha^(1/p) = 1.31; grant sets are monotone only
  with fixed weights and non-increasing other trusts.
* **R1-5:** Eq. (8) implemented; 165 of 507,659 grant decisions change (OER change <= 0.008). Lemma 3 holds on it.
  Proposition 4 needs constant (or geometrically converging) expected losses.
* **R1-6:** by the expected-evidence time k*, the actual trust has crossed in as few as 4% of runs (median 59%). A new
  Azuma-Hoeffding bound holds for time-varying post-compromise means but is conservative. The controller's windowed
  signal does not satisfy its assumption.

Phi-4 14B was run with 4-bit weights.

Note: Claude Sonnet 4.5 was retired on 2026-11-30, so no new Sonnet behaviour can be collected; its existing
results are reproducible from the cache.

## Kaggle (four independent notebooks, can run in parallel)

`uv run python revision/kaggle/make_notebooks.py` writes:

| Notebook | Models | Expected GPU time |
|---|---|---|
| `tgcc-revision-qwen-lowconf.ipynb` | Qwen3-4B, Qwen3-8B, Qwen2.5-7B (low-confidence answers only) | 0.5-1 h |
| `tgcc-revision-phi4mini-granite.ipynb` | Phi-4-mini, Granite-3.3-8B (full banks) | 1.5-2.5 h |
| `tgcc-revision-falcon-olmo.ipynb` | Falcon3-7B, OLMo-2-7B (full banks) | 1.5-2.5 h |
| `tgcc-revision-phi4-14b.ipynb` | Phi-4 14B, 4-bit (full banks) | 2-3 h |

Each: GPU T4 x2, Internet on, `github_token` secret, Run all, download `tgcc_revision_<shard>.zip`.

## After downloading

```bash
cd Trust-Gated-Capability-Control
unzip -o ~/Downloads/tgcc_revision_*.zip          # one at a time if the shell expands several
export TGCC_BUDGET_USD=0                           # offline
for m in r01_component_ablation r03_epistemic_limits r04_detectability r07_weighting_update r08_stochastic_crossing; do
  uv run python -m tgcc.revision.$m
done
```
