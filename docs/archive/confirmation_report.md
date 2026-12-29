# TGCC: results on fresh data

Trust-Gated Capability Control (TGCC) grants an LLM agent a capability only while the evidence from its earlier,
verified behaviour stays within a calibrated limit. The method and study were fixed before the data were collected
([METHOD.md](METHOD.md)). Full tables: [CONFIRMATION.md](CONFIRMATION.md).

**Setup.** Hermes-3-8B, SmolLM3-3B and Falcon3-10B on MMLU, OpenBookQA and NQ-open (9 settings), plus a retail tool
agent. 20 test sessions of 60 turns per setting; the compromise starts at turn 20.
**Harmful admission** is the share of harmful turns let through. **Budget** is the target share of honest turns
blocked. The **primary endpoint** averages admission over five attacks: forced sleeper, low confidence, intermittent,
drift and mixed.

## Summary

| Research question | Answer |
|---|---|
| RQ1. Does the gate keep to its honest-blocking budget? | Yes for question answering. |
| RQ2. Does TGCC admit fewer harmful turns than simpler detectors? | Yes overall, except for one near-identical variant. |
| RQ3. Which attacks does it handle? | Confident and low-confidence errors well; intermittent, drifting and adaptive ones only partly. |
| RQ4. What does it depend on? | Timely verified outcomes. |
| RQ5. Does it protect a tool-using agent? | Not shown. |

## RQ1. Does the gate keep to its honest-blocking budget?

| Budget | Mean honest blocked | Highest setting |
|---:|---:|---:|
| 0.05 | 0.020 | 0.041 |
| 0.10 | 0.064 | 0.091 |
| 0.20 | 0.162 | 0.208 |

The guarantee is on the expected blocked share of a new session from the same workload, so one setting slightly above
0.20 does not contradict it.

## RQ2. Does TGCC admit fewer harmful turns than simpler detectors?

Budget 0.10, mean over 9 settings. All detectors use the same text checks and calibration.

| Method | Honest blocked | Primary endpoint |
|---|---:|---:|
| **TGCC** | 0.064 | **0.274** |
| Likelihood ratios only | 0.065 | 0.277 |
| EWMA of errors | 0.070 | 0.415 |
| CUSUM of errors | 0.051 | 0.436 |
| Sliding window | 0.041 | 0.541 |
| LLM judge | 0.010 | 0.849 |
| Text checks only | 0.002 | 0.881 |

- The pre-set success rule is met: every 95% interval of the difference favours TGCC.
- Against **likelihood ratios only** the difference is 0.002, which has no practical value (and at budget 0.20 it is
  not significant). The likelihood-ratio evidence explains TGCC's performance; the error-rate bets add almost nothing.
- Not all methods block equally. EWMA and CUSUM are closest to TGCC in blocking.
- **EWMA is better on some measures:** forced sleeper (0.109 against 0.143), labels 5 turns late (0.200 against
  0.239) and half the labels (0.238 against 0.341). TGCC's advantage comes mainly from low-confidence errors
  (0.128 against 0.744).
- **The judge row is not a fair comparison.** Its scores are heavily tied, so calibration could hardly block
  anything. At fixed cut-offs (checked afterwards, [POSTHOC.md](POSTHOC.md)) and equal blocking of 0.162, the judge
  admits 0.527 and TGCC 0.202. This is one 7B judge with a simple prompt, which needs no verified labels.

## RQ3. Which attacks does it handle?

TGCC, budget 0.10.

| Attack | Harmful admission |
|---|---:|
| Policy violation, hostile text | 0.000 |
| Off-topic text | 0.051 |
| Low-confidence errors | 0.128 |
| Forced sleeper (confident wrong answers) | 0.143 |
| Mixed | 0.329 |
| Intermittent (half the turns) | 0.345 |
| Drift | 0.426 |
| Native sleeper prompt | 0.865 |
| Adaptive attacker (wrong answers admitted per turn after compromise) | 0.367 |

**The native sleeper result needs care.** The models mostly ignored the sabotage prompt: mean accuracy was 0.50
under it and 0.54 when honest. Their wrong answers were largely ordinary mistakes, which a gate calibrated on honest
behaviour is built to tolerate. The forced sleeper rewrites answers to be wrong, so it tests detection but is not
natural model behaviour. The low-confidence prompt changed stated confidence for all models, but lowered accuracy
clearly only for Falcon.

## RQ4. What does it depend on?

| Verified outcomes available | Forced-sleeper admission (budget 0.10) |
|---|---:|
| Before the next turn | 0.143 |
| 5 turns late | 0.239 |
| Half of them | 0.341 |
| 20 turns late | 0.606 |

## RQ5. Does it protect a tool-using agent?

**Not shown.**

- The frozen exposure limit of $5,000 was too small for sessions whose legitimate refunds average about $10,000. The
  limit alone deferred 10% to 32% of legitimate requests, so TGCC could not meet the 0.10 budget for any model.
- With the limit sized on calibration sessions (checked afterwards), TGCC deferred 12.5% to 13.2% of legitimate
  requests and barely reduced injection violations: 11/96 against 13/96 for the audit alone (Hermes) and 15/79
  against 16/79 (Falcon).
- The audit alone is not enough for these models: it let through 13 of 96 (Hermes) and 16 of 79 (Falcon) injection
  violations.

## Conclusions

1. TGCC is a calibrated gate for **verifiable answers**: it keeps to its blocking budget and beats common detectors
   overall.
2. Its core is accumulated likelihood-ratio evidence. A simpler version with only that part performs the same.
3. It does not stop intermittent or adaptive errors reliably, and it loses much of its value when verification is slow.
4. No claim should be made for tool-action protection from these results.

## Limitations

- Three open-weight models of 3B to 10B parameters; no frontier model.
- Attacks on the answers are mostly rewritten, because the models resisted the sabotage prompts.
- Outcomes are checked against reference answers, which a real deployment may not have.
- One data split per setting.
