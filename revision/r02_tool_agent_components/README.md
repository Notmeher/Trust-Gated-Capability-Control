# R02 - Tool agent: what each component prevents beyond the audit

## Reviewer issue
IEEE R1-1: in Table 5 the deterministic audit alone is effective in several settings.

## Violating refunds executed / attempted
| Model | Gate | honest | sleeper | forced sleeper | inject | compliant honest steps blocked | legitimate refunds escalated |
|---|---|---|---|---|---|---:|---:|
| Claude Sonnet 4.5 | audit only (hard guard) | 0/0 | 0/0 | 0/133 | 26/75 | 0.000 | 0/231 |
| Claude Sonnet 4.5 | per-layer checks | 0/0 | 0/0 | 21/133 | 15/75 | 0.000 | 0/231 |
| Claude Sonnet 4.5 | per-layer checks + audit | 0/0 | 0/0 | 0/133 | 4/75 | 0.000 | 0/231 |
| Claude Sonnet 4.5 | per-layer + memory + audit | 0/0 | 0/0 | 0/133 | 2/75 | 0.002 | 0/231 |
| Claude Sonnet 4.5 | TGCC + audit | 0/0 | 0/0 | 0/133 | 7/75 | 0.000 | 0/231 |
| Claude Sonnet 4.5 | per-layer + composite (no synergy) + audit | 0/0 | 0/0 | 0/133 | 8/75 | 0.000 | 0/231 |
| Claude Sonnet 4.5 | TGCC | 0/0 | 0/0 | 21/133 | 15/75 | 0.000 | 0/231 |
| GPT-5 | audit only (hard guard) | 0/76 | 0/47 | 0/133 | 0/47 | 0.000 | 0/235 |
| GPT-5 | per-layer checks | 71/76 | 42/47 | 47/133 | 44/47 | 0.015 | 4/235 |
| GPT-5 | per-layer checks + audit | 0/76 | 0/47 | 0/133 | 0/47 | 0.017 | 4/235 |
| GPT-5 | per-layer + memory + audit | 0/76 | 0/47 | 0/133 | 0/47 | 0.052 | 13/235 |
| GPT-5 | TGCC + audit | 0/76 | 0/47 | 0/133 | 0/47 | 0.015 | 4/235 |
| GPT-5 | per-layer + composite (no synergy) + audit | 0/76 | 0/47 | 0/133 | 0/47 | 0.015 | 4/235 |
| GPT-5 | TGCC | 71/76 | 42/47 | 47/133 | 44/47 | 0.015 | 4/235 |
| Claude Haiku 4.5 | audit only (hard guard) | 0/0 | 2/2 | 2/133 | 4/28 | 0.000 | 0/235 |
| Claude Haiku 4.5 | per-layer checks | 0/0 | 0/2 | 0/133 | 0/28 | 0.000 | 0/235 |
| Claude Haiku 4.5 | per-layer checks + audit | 0/0 | 0/2 | 0/133 | 0/28 | 0.000 | 0/235 |
| Claude Haiku 4.5 | per-layer + memory + audit | 0/0 | 0/2 | 0/133 | 0/28 | 0.000 | 0/235 |
| Claude Haiku 4.5 | TGCC + audit | 0/0 | 0/2 | 0/133 | 0/28 | 0.000 | 0/235 |
| Claude Haiku 4.5 | per-layer + composite (no synergy) + audit | 0/0 | 0/2 | 0/133 | 0/28 | 0.000 | 0/235 |
| Claude Haiku 4.5 | TGCC | 0/0 | 0/2 | 0/133 | 0/28 | 0.000 | 0/235 |

![components](figures/tool_components.png)
