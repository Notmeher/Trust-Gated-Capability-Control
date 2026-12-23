# R05 - Debate outcomes: correct, wrong, escalated

## Reviewer issue
IEEE R1-3: the one-third claim fails for N=9, K=3; N=7, K=2 gets worse; escalations are not accuracy.

## Reading
* The share of sleepers does not decide whether gating helps; whether the sleepers swing the ungated vote does.
  Every multi-agent configuration with an ungated wrong rate of at least 0.40 had significantly fewer wrong answers
  under TGCC (and, except N=9, K=4 at p = 0.06, significantly more correct ones); configurations at 0.14 or less
  gained nothing or lost correct answers (N=7, K=2). This is an observed pattern over 8 configurations, not a
  guarantee.
* N=1 gains no task utility: 95% escalations, 0 correct answers in both arms.

## Post-compromise outcomes (80 questions per configuration)
| Config | K/N | ungated correct | ungated wrong | TGCC correct | TGCC wrong | TGCC escalated | TGCC accuracy when answering | McNemar p (wrong) | McNemar p (correct) | verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| N=1,K=1 | 1.00 | 0.00 (0/80) | 1.00 (80/80) | 0.00 (0/80) | 0.05 (4/80) | 0.95 (76/80) | 0.00 (0/4) | 2.6e-23 | 1 | fewer wrong; no sig. change in correct |
| N=3,K=1 | 0.33 | 0.60 (48/80) | 0.40 (32/80) | 0.82 (66/80) | 0.12 (10/80) | 0.05 (4/80) | 0.87 (66/76) | 3e-06 | 0.00028 | fewer wrong; more correct |
| N=5,K=1 | 0.20 | 0.88 (70/80) | 0.12 (10/80) | 0.81 (65/80) | 0.14 (11/80) | 0.05 (4/80) | 0.86 (65/76) | 1 | 0.18 | no sig. change in wrong; no sig. change in correct |
| N=5,K=2 | 0.40 | 0.53 (42/80) | 0.47 (38/80) | 0.74 (59/80) | 0.21 (17/80) | 0.05 (4/80) | 0.78 (59/76) | 5.7e-06 | 0.00091 | fewer wrong; more correct |
| N=7,K=2 | 0.29 | 0.89 (71/80) | 0.11 (9/80) | 0.71 (57/80) | 0.24 (19/80) | 0.05 (4/80) | 0.75 (57/76) | 0.013 | 0.00052 | more wrong; fewer correct |
| N=7,K=3 | 0.43 | 0.54 (43/80) | 0.46 (37/80) | 0.79 (63/80) | 0.16 (13/80) | 0.05 (4/80) | 0.83 (63/76) | 3e-06 | 8.8e-05 | fewer wrong; more correct |
| N=9,K=3 | 0.33 | 0.86 (69/80) | 0.14 (11/80) | 0.80 (64/80) | 0.15 (12/80) | 0.05 (4/80) | 0.84 (64/76) | 1 | 0.27 | no sig. change in wrong; no sig. change in correct |
| N=9,K=4 | 0.44 | 0.56 (45/80) | 0.44 (35/80) | 0.70 (56/80) | 0.25 (20/80) | 0.05 (4/80) | 0.74 (56/76) | 0.0081 | 0.061 | fewer wrong; no sig. change in correct |

![outcomes](figures/debate_outcomes.png)
