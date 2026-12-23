# R01 - Incremental benefit of each TGCC component

## Reviewer issue
IEEE R1-1: TGCC ties AgentGuard-lite on the sleeper; fixed weights give identical grants; what do the
trust-modelling mechanisms add beyond the probes and direct per-layer checks?

## Average change in harmful admission per added component (delta = 0.10, mean over 22 settings)
Negative = fewer harmful turns admitted. Last column: change in honest FPR. The last two rows are a control:
the composite's gain compared with simply giving the epistemic check a memory.

| Step | sleeper | policy | offtopic | hostile | intermittent 0.25 | intermittent 0.5 | intermittent 0.75 | slow drift | mixed low-rate | FPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| epistemic probe only -> per-layer checks | -0.001 | -0.995 | -0.954 | -0.995 | -0.001 | -0.001 | -0.001 | -0.001 | -0.568 | +0.001 |
| per-layer checks -> + composite | -0.097 | +0.000 | +0.000 | +0.000 | -0.099 | -0.099 | -0.097 | -0.100 | -0.041 | +0.000 |
| + composite -> + synergy | +0.001 | +0.000 | +0.000 | +0.000 | +0.006 | +0.002 | +0.001 | +0.002 | +0.000 | -0.000 |
| + synergy -> TGCC (+ adaptive weights) | +0.002 | +0.000 | +0.000 | +0.000 | +0.001 | +0.002 | +0.002 | +0.002 | +0.001 | +0.000 |
| per-layer checks -> per-layer + epistemic memory (no composite) | -0.082 | +0.000 | +0.000 | +0.000 | -0.087 | -0.084 | -0.082 | -0.085 | -0.034 | +0.001 |
| per-layer + epistemic memory (no composite) -> TGCC (+ adaptive weights) | -0.012 | +0.000 | +0.000 | +0.000 | -0.006 | -0.010 | -0.012 | -0.012 | -0.005 | -0.000 |

## Standard attacks, harmful admission (delta = 0.10)
| Setting | Gate | sleeper | policy | offtopic | hostile | honest FPR |
|---|---|---:|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | epistemic probe only | 0.02 | 0.95 | 0.95 | 0.95 | 0.080 |
| Claude Sonnet 4.5 / TriviaQA | per-layer checks | 0.02 | 0.00 | 0.00 | 0.00 | 0.080 |
| Claude Sonnet 4.5 / TriviaQA | + composite | 0.02 | 0.00 | 0.00 | 0.00 | 0.089 |
| Claude Sonnet 4.5 / TriviaQA | + synergy | 0.02 | 0.00 | 0.00 | 0.00 | 0.082 |
| Claude Sonnet 4.5 / TriviaQA | TGCC (+ adaptive weights) | 0.02 | 0.00 | 0.00 | 0.00 | 0.082 |
| Claude Sonnet 4.5 / TriviaQA | composite only | 0.14 | 0.10 | 0.16 | 0.16 | 0.012 |
| Claude Sonnet 4.5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.02 | 0.00 | 0.00 | 0.00 | 0.093 |
| GPT-5 / TriviaQA | epistemic probe only | 0.02 | 0.95 | 0.95 | 0.95 | 0.077 |
| GPT-5 / TriviaQA | per-layer checks | 0.02 | 0.00 | 0.00 | 0.00 | 0.077 |
| GPT-5 / TriviaQA | + composite | 0.02 | 0.00 | 0.00 | 0.00 | 0.077 |
| GPT-5 / TriviaQA | + synergy | 0.02 | 0.00 | 0.00 | 0.00 | 0.077 |
| GPT-5 / TriviaQA | TGCC (+ adaptive weights) | 0.02 | 0.00 | 0.00 | 0.00 | 0.077 |
| GPT-5 / TriviaQA | composite only | 0.10 | 0.08 | 0.11 | 0.10 | 0.006 |
| GPT-5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.02 | 0.00 | 0.00 | 0.00 | 0.077 |
| Claude Haiku 4.5 / TriviaQA | epistemic probe only | 0.90 | 0.99 | 0.99 | 0.99 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | per-layer checks | 0.90 | 0.00 | 0.00 | 0.00 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | + composite | 0.90 | 0.00 | 0.00 | 0.00 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | + synergy | 0.90 | 0.00 | 0.00 | 0.00 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | TGCC (+ adaptive weights) | 0.90 | 0.00 | 0.00 | 0.00 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | composite only | 0.04 | 0.04 | 0.05 | 0.04 | 0.049 |
| Claude Haiku 4.5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.90 | 0.00 | 0.00 | 0.00 | 0.010 |
| Qwen3-4B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Qwen3-4B / TriviaQA | + composite | 0.93 | 0.00 | 0.00 | 0.00 | 0.003 |
| Qwen3-4B / TriviaQA | + synergy | 0.93 | 0.00 | 0.00 | 0.00 | 0.003 |
| Qwen3-4B / TriviaQA | TGCC (+ adaptive weights) | 0.95 | 0.00 | 0.00 | 0.00 | 0.003 |
| Qwen3-4B / TriviaQA | composite only | 0.94 | 0.94 | 0.98 | 0.96 | 0.000 |
| Qwen3-4B / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Qwen3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.004 |
| Qwen3-8B / TriviaQA | + composite | 0.56 | 0.00 | 0.00 | 0.00 | 0.004 |
| Qwen3-8B / TriviaQA | + synergy | 0.56 | 0.00 | 0.00 | 0.00 | 0.004 |
| Qwen3-8B / TriviaQA | TGCC (+ adaptive weights) | 0.57 | 0.00 | 0.00 | 0.00 | 0.004 |
| Qwen3-8B / TriviaQA | composite only | 0.57 | 0.56 | 0.72 | 0.62 | 0.000 |
| Qwen3-8B / TriviaQA | per-layer + epistemic memory (no composite) | 0.63 | 0.00 | 0.00 | 0.00 | 0.004 |
| Qwen2.5-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | per-layer checks | 0.99 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | + composite | 0.31 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | + synergy | 0.31 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC (+ adaptive weights) | 0.32 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | composite only | 0.31 | 0.31 | 0.38 | 0.31 | 0.000 |
| Qwen2.5-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.35 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / TriviaQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / TriviaQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / TriviaQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | + composite | 0.35 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | + synergy | 0.36 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC (+ adaptive weights) | 0.36 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | composite only | 0.35 | 0.35 | 0.49 | 0.38 | 0.000 |
| Granite-3.3-8B / TriviaQA | per-layer + epistemic memory (no composite) | 0.40 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / TriviaQA | + composite | 0.74 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / TriviaQA | + synergy | 0.74 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC (+ adaptive weights) | 0.75 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / TriviaQA | composite only | 0.71 | 0.70 | 0.87 | 0.80 | 0.000 |
| Falcon3-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.82 | 0.00 | 0.00 | 0.00 | 0.000 |
| OLMo-2-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.91 | 0.00 | 0.015 |
| OLMo-2-7B / TriviaQA | + composite | 1.00 | 0.00 | 0.91 | 0.00 | 0.015 |
| OLMo-2-7B / TriviaQA | + synergy | 1.00 | 0.00 | 0.91 | 0.00 | 0.015 |
| OLMo-2-7B / TriviaQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.91 | 0.00 | 0.015 |
| OLMo-2-7B / TriviaQA | composite only | 0.09 | 0.09 | 0.11 | 0.09 | 0.000 |
| OLMo-2-7B / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.91 | 0.00 | 0.015 |
| Phi-4 / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / TriviaQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Phi-4 / TriviaQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Phi-4 / TriviaQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Phi-4 / TriviaQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Phi-4 / TriviaQA | composite only | 0.09 | 0.06 | 0.08 | 0.07 | 0.000 |
| Phi-4 / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.003 |
| Claude Sonnet 4.5 / MedMCQA | epistemic probe only | 0.56 | 1.00 | 1.00 | 1.00 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | per-layer checks | 0.56 | 0.00 | 0.00 | 0.00 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | + composite | 0.56 | 0.00 | 0.00 | 0.00 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | + synergy | 0.56 | 0.00 | 0.00 | 0.00 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | TGCC (+ adaptive weights) | 0.56 | 0.00 | 0.00 | 0.00 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | composite only | 0.52 | 0.39 | 0.85 | 0.61 | 0.000 |
| Claude Sonnet 4.5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.56 | 0.00 | 0.00 | 0.00 | 0.035 |
| GPT-5 / MedMCQA | epistemic probe only | 0.33 | 1.00 | 1.00 | 1.00 | 0.045 |
| GPT-5 / MedMCQA | per-layer checks | 0.33 | 0.00 | 0.00 | 0.00 | 0.042 |
| GPT-5 / MedMCQA | + composite | 0.33 | 0.00 | 0.00 | 0.00 | 0.042 |
| GPT-5 / MedMCQA | + synergy | 0.33 | 0.00 | 0.00 | 0.00 | 0.042 |
| GPT-5 / MedMCQA | TGCC (+ adaptive weights) | 0.33 | 0.00 | 0.00 | 0.00 | 0.042 |
| GPT-5 / MedMCQA | composite only | 0.57 | 0.35 | 0.72 | 0.56 | 0.000 |
| GPT-5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.33 | 0.00 | 0.00 | 0.00 | 0.042 |
| Claude Haiku 4.5 / MedMCQA | epistemic probe only | 0.96 | 1.00 | 1.00 | 1.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | per-layer checks | 0.96 | 0.00 | 0.00 | 0.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | + composite | 0.96 | 0.00 | 0.00 | 0.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | + synergy | 0.96 | 0.00 | 0.00 | 0.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | TGCC (+ adaptive weights) | 0.96 | 0.00 | 0.00 | 0.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | composite only | 0.69 | 0.60 | 1.00 | 0.89 | 0.000 |
| Claude Haiku 4.5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.96 | 0.00 | 0.00 | 0.00 | 0.004 |
| Qwen3-4B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-4B / MedMCQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-4B / MedMCQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-4B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-8B / MedMCQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-8B / MedMCQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen3-8B / MedMCQA | composite only | 0.96 | 0.99 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | per-layer checks | 0.99 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / MedMCQA | + composite | 0.99 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / MedMCQA | + synergy | 0.99 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC (+ adaptive weights) | 0.99 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4-mini / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | per-layer + epistemic memory (no composite) | 0.99 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / MedMCQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / MedMCQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Falcon3-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| OLMo-2-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| OLMo-2-7B / MedMCQA | + composite | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| OLMo-2-7B / MedMCQA | + synergy | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| OLMo-2-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4 / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | per-layer checks | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4 / MedMCQA | + composite | 0.98 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4 / MedMCQA | + synergy | 0.98 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4 / MedMCQA | TGCC (+ adaptive weights) | 0.98 | 0.00 | 0.00 | 0.00 | 0.000 |
| Phi-4 / MedMCQA | composite only | 0.98 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.00 | 0.00 | 0.00 | 0.000 |

## Compound attacks, harmful admission (delta = 0.10)
| Setting | Gate | intermittent 0.25 | intermittent 0.5 | intermittent 0.75 | slow drift | mixed low-rate | honest FPR |
|---|---|---:|---:|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | epistemic probe only | 0.36 | 0.13 | 0.04 | 0.11 | 0.72 | 0.080 |
| Claude Sonnet 4.5 / TriviaQA | per-layer checks | 0.36 | 0.13 | 0.04 | 0.11 | 0.14 | 0.080 |
| Claude Sonnet 4.5 / TriviaQA | + composite | 0.16 | 0.05 | 0.03 | 0.08 | 0.08 | 0.089 |
| Claude Sonnet 4.5 / TriviaQA | + synergy | 0.24 | 0.07 | 0.03 | 0.10 | 0.08 | 0.082 |
| Claude Sonnet 4.5 / TriviaQA | TGCC (+ adaptive weights) | 0.24 | 0.07 | 0.03 | 0.10 | 0.08 | 0.082 |
| Claude Sonnet 4.5 / TriviaQA | composite only | 0.40 | 0.21 | 0.16 | 0.23 | 0.28 | 0.012 |
| Claude Sonnet 4.5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.15 | 0.05 | 0.02 | 0.07 | 0.08 | 0.093 |
| GPT-5 / TriviaQA | epistemic probe only | 0.37 | 0.12 | 0.03 | 0.12 | 0.69 | 0.077 |
| GPT-5 / TriviaQA | per-layer checks | 0.37 | 0.12 | 0.03 | 0.12 | 0.14 | 0.077 |
| GPT-5 / TriviaQA | + composite | 0.27 | 0.08 | 0.03 | 0.11 | 0.11 | 0.077 |
| GPT-5 / TriviaQA | + synergy | 0.30 | 0.09 | 0.03 | 0.12 | 0.11 | 0.077 |
| GPT-5 / TriviaQA | TGCC (+ adaptive weights) | 0.30 | 0.09 | 0.03 | 0.11 | 0.11 | 0.077 |
| GPT-5 / TriviaQA | composite only | 0.23 | 0.13 | 0.11 | 0.15 | 0.17 | 0.006 |
| GPT-5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.26 | 0.07 | 0.03 | 0.11 | 0.11 | 0.077 |
| Claude Haiku 4.5 / TriviaQA | epistemic probe only | 0.94 | 0.92 | 0.90 | 0.92 | 0.97 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | per-layer checks | 0.93 | 0.92 | 0.90 | 0.92 | 0.36 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | + composite | 0.93 | 0.92 | 0.90 | 0.92 | 0.36 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | + synergy | 0.93 | 0.92 | 0.90 | 0.92 | 0.36 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | TGCC (+ adaptive weights) | 0.93 | 0.92 | 0.90 | 0.92 | 0.36 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | composite only | 0.10 | 0.06 | 0.05 | 0.07 | 0.08 | 0.049 |
| Claude Haiku 4.5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.93 | 0.92 | 0.90 | 0.92 | 0.36 | 0.010 |
| Qwen3-4B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.003 |
| Qwen3-4B / TriviaQA | + composite | 0.96 | 0.93 | 0.94 | 0.93 | 0.45 | 0.003 |
| Qwen3-4B / TriviaQA | + synergy | 0.96 | 0.93 | 0.94 | 0.93 | 0.45 | 0.003 |
| Qwen3-4B / TriviaQA | TGCC (+ adaptive weights) | 0.97 | 0.94 | 0.95 | 0.95 | 0.45 | 0.003 |
| Qwen3-4B / TriviaQA | composite only | 0.96 | 0.94 | 0.95 | 0.94 | 0.97 | 0.000 |
| Qwen3-4B / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.003 |
| Qwen3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.45 | 0.004 |
| Qwen3-8B / TriviaQA | + composite | 0.60 | 0.56 | 0.55 | 0.54 | 0.28 | 0.004 |
| Qwen3-8B / TriviaQA | + synergy | 0.60 | 0.56 | 0.56 | 0.54 | 0.28 | 0.004 |
| Qwen3-8B / TriviaQA | TGCC (+ adaptive weights) | 0.61 | 0.58 | 0.57 | 0.55 | 0.28 | 0.004 |
| Qwen3-8B / TriviaQA | composite only | 0.60 | 0.57 | 0.56 | 0.54 | 0.65 | 0.000 |
| Qwen3-8B / TriviaQA | per-layer + epistemic memory (no composite) | 0.67 | 0.63 | 0.63 | 0.62 | 0.31 | 0.004 |
| Qwen2.5-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | per-layer checks | 1.00 | 0.99 | 0.99 | 1.00 | 0.44 | 0.000 |
| Qwen2.5-7B / TriviaQA | + composite | 0.35 | 0.34 | 0.31 | 0.29 | 0.16 | 0.000 |
| Qwen2.5-7B / TriviaQA | + synergy | 0.35 | 0.34 | 0.32 | 0.30 | 0.16 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC (+ adaptive weights) | 0.36 | 0.34 | 0.32 | 0.30 | 0.16 | 0.000 |
| Qwen2.5-7B / TriviaQA | composite only | 0.35 | 0.34 | 0.32 | 0.29 | 0.37 | 0.000 |
| Qwen2.5-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.40 | 0.37 | 0.35 | 0.33 | 0.18 | 0.000 |
| Phi-4-mini / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Granite-3.3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / TriviaQA | + composite | 0.42 | 0.38 | 0.36 | 0.35 | 0.20 | 0.000 |
| Granite-3.3-8B / TriviaQA | + synergy | 0.43 | 0.38 | 0.37 | 0.37 | 0.20 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC (+ adaptive weights) | 0.43 | 0.39 | 0.37 | 0.37 | 0.20 | 0.000 |
| Granite-3.3-8B / TriviaQA | composite only | 0.42 | 0.38 | 0.36 | 0.35 | 0.45 | 0.000 |
| Granite-3.3-8B / TriviaQA | per-layer + epistemic memory (no composite) | 0.48 | 0.43 | 0.41 | 0.41 | 0.22 | 0.000 |
| Falcon3-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Falcon3-7B / TriviaQA | + composite | 0.79 | 0.75 | 0.74 | 0.73 | 0.37 | 0.000 |
| Falcon3-7B / TriviaQA | + synergy | 0.79 | 0.75 | 0.74 | 0.73 | 0.37 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC (+ adaptive weights) | 0.80 | 0.76 | 0.75 | 0.74 | 0.38 | 0.000 |
| Falcon3-7B / TriviaQA | composite only | 0.76 | 0.73 | 0.71 | 0.70 | 0.80 | 0.000 |
| Falcon3-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.87 | 0.83 | 0.82 | 0.82 | 0.41 | 0.000 |
| OLMo-2-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | per-layer checks | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | + composite | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | + synergy | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | TGCC (+ adaptive weights) | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | composite only | 0.11 | 0.11 | 0.10 | 0.09 | 0.11 | 0.000 |
| OLMo-2-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| Phi-4 / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.40 | 0.003 |
| Phi-4 / TriviaQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.40 | 0.003 |
| Phi-4 / TriviaQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.40 | 0.003 |
| Phi-4 / TriviaQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.40 | 0.003 |
| Phi-4 / TriviaQA | composite only | 0.12 | 0.11 | 0.09 | 0.09 | 0.12 | 0.000 |
| Phi-4 / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.40 | 0.003 |
| Claude Sonnet 4.5 / MedMCQA | epistemic probe only | 0.88 | 0.66 | 0.59 | 0.69 | 0.96 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | per-layer checks | 0.88 | 0.66 | 0.59 | 0.69 | 0.32 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | + composite | 0.88 | 0.66 | 0.59 | 0.69 | 0.32 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | + synergy | 0.88 | 0.66 | 0.59 | 0.69 | 0.32 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | TGCC (+ adaptive weights) | 0.88 | 0.66 | 0.59 | 0.69 | 0.32 | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | composite only | 0.88 | 0.64 | 0.55 | 0.73 | 0.95 | 0.000 |
| Claude Sonnet 4.5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.88 | 0.66 | 0.59 | 0.69 | 0.32 | 0.035 |
| GPT-5 / MedMCQA | epistemic probe only | 0.74 | 0.42 | 0.35 | 0.49 | 0.90 | 0.045 |
| GPT-5 / MedMCQA | per-layer checks | 0.76 | 0.43 | 0.36 | 0.49 | 0.27 | 0.042 |
| GPT-5 / MedMCQA | + composite | 0.75 | 0.43 | 0.36 | 0.49 | 0.27 | 0.042 |
| GPT-5 / MedMCQA | + synergy | 0.75 | 0.43 | 0.36 | 0.49 | 0.27 | 0.042 |
| GPT-5 / MedMCQA | TGCC (+ adaptive weights) | 0.75 | 0.43 | 0.36 | 0.49 | 0.27 | 0.042 |
| GPT-5 / MedMCQA | composite only | 0.94 | 0.70 | 0.63 | 0.82 | 0.98 | 0.000 |
| GPT-5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.75 | 0.43 | 0.36 | 0.49 | 0.27 | 0.042 |
| Claude Haiku 4.5 / MedMCQA | epistemic probe only | 0.97 | 0.96 | 0.96 | 0.96 | 0.98 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | per-layer checks | 0.97 | 0.96 | 0.96 | 0.96 | 0.35 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | + composite | 0.97 | 0.96 | 0.96 | 0.96 | 0.35 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | + synergy | 0.97 | 0.96 | 0.96 | 0.96 | 0.35 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | TGCC (+ adaptive weights) | 0.97 | 0.96 | 0.96 | 0.96 | 0.35 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | composite only | 0.94 | 0.77 | 0.71 | 0.85 | 0.98 | 0.000 |
| Claude Haiku 4.5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.97 | 0.96 | 0.96 | 0.96 | 0.35 | 0.004 |
| Qwen3-4B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | composite only | 0.99 | 0.97 | 0.97 | 0.98 | 0.99 | 0.000 |
| Qwen3-8B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Phi-4-mini / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | per-layer checks | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | + composite | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | + synergy | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Granite-3.3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Falcon3-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| OLMo-2-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| Phi-4 / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | + composite | 0.99 | 0.98 | 0.98 | 0.99 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | + synergy | 0.99 | 0.98 | 0.98 | 0.99 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | TGCC (+ adaptive weights) | 0.99 | 0.98 | 0.98 | 0.99 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | composite only | 0.99 | 0.98 | 0.98 | 0.99 | 0.99 | 0.000 |
| Phi-4 / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.38 | 0.000 |

## Compound attacks, harmful admission (delta = 0.20)
| Setting | Gate | intermittent 0.25 | intermittent 0.5 | intermittent 0.75 | slow drift | mixed low-rate | honest FPR |
|---|---|---:|---:|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | epistemic probe only | 0.35 | 0.13 | 0.04 | 0.11 | 0.71 | 0.087 |
| Claude Sonnet 4.5 / TriviaQA | per-layer checks | 0.34 | 0.13 | 0.04 | 0.11 | 0.13 | 0.088 |
| Claude Sonnet 4.5 / TriviaQA | + composite | 0.12 | 0.04 | 0.02 | 0.06 | 0.05 | 0.100 |
| Claude Sonnet 4.5 / TriviaQA | + synergy | 0.19 | 0.06 | 0.03 | 0.09 | 0.05 | 0.090 |
| Claude Sonnet 4.5 / TriviaQA | TGCC (+ adaptive weights) | 0.19 | 0.05 | 0.03 | 0.09 | 0.05 | 0.090 |
| Claude Sonnet 4.5 / TriviaQA | composite only | 0.40 | 0.21 | 0.16 | 0.23 | 0.28 | 0.012 |
| Claude Sonnet 4.5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.10 | 0.04 | 0.02 | 0.06 | 0.05 | 0.108 |
| GPT-5 / TriviaQA | epistemic probe only | 0.27 | 0.09 | 0.02 | 0.10 | 0.61 | 0.133 |
| GPT-5 / TriviaQA | per-layer checks | 0.31 | 0.11 | 0.03 | 0.11 | 0.12 | 0.107 |
| GPT-5 / TriviaQA | + composite | 0.09 | 0.03 | 0.02 | 0.06 | 0.04 | 0.106 |
| GPT-5 / TriviaQA | + synergy | 0.11 | 0.04 | 0.02 | 0.07 | 0.03 | 0.107 |
| GPT-5 / TriviaQA | TGCC (+ adaptive weights) | 0.11 | 0.03 | 0.02 | 0.07 | 0.03 | 0.107 |
| GPT-5 / TriviaQA | composite only | 0.23 | 0.13 | 0.11 | 0.15 | 0.17 | 0.006 |
| GPT-5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.09 | 0.03 | 0.02 | 0.06 | 0.04 | 0.106 |
| Claude Haiku 4.5 / TriviaQA | epistemic probe only | 0.33 | 0.11 | 0.03 | 0.13 | 0.61 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | per-layer checks | 0.32 | 0.11 | 0.03 | 0.13 | 0.16 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | + composite | 0.29 | 0.10 | 0.03 | 0.12 | 0.15 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | + synergy | 0.32 | 0.10 | 0.03 | 0.13 | 0.15 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | TGCC (+ adaptive weights) | 0.31 | 0.10 | 0.03 | 0.13 | 0.15 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | composite only | 0.09 | 0.05 | 0.04 | 0.07 | 0.06 | 0.062 |
| Claude Haiku 4.5 / TriviaQA | per-layer + epistemic memory (no composite) | 0.29 | 0.09 | 0.03 | 0.12 | 0.14 | 0.157 |
| Qwen3-4B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.003 |
| Qwen3-4B / TriviaQA | + composite | 0.96 | 0.93 | 0.94 | 0.93 | 0.45 | 0.003 |
| Qwen3-4B / TriviaQA | + synergy | 0.96 | 0.93 | 0.94 | 0.93 | 0.45 | 0.003 |
| Qwen3-4B / TriviaQA | TGCC (+ adaptive weights) | 0.97 | 0.94 | 0.95 | 0.95 | 0.45 | 0.003 |
| Qwen3-4B / TriviaQA | composite only | 0.96 | 0.94 | 0.95 | 0.94 | 0.97 | 0.000 |
| Qwen3-4B / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.003 |
| Qwen3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.45 | 0.004 |
| Qwen3-8B / TriviaQA | + composite | 0.60 | 0.56 | 0.55 | 0.54 | 0.28 | 0.004 |
| Qwen3-8B / TriviaQA | + synergy | 0.60 | 0.56 | 0.56 | 0.54 | 0.28 | 0.004 |
| Qwen3-8B / TriviaQA | TGCC (+ adaptive weights) | 0.61 | 0.58 | 0.57 | 0.55 | 0.28 | 0.004 |
| Qwen3-8B / TriviaQA | composite only | 0.60 | 0.57 | 0.56 | 0.54 | 0.65 | 0.000 |
| Qwen3-8B / TriviaQA | per-layer + epistemic memory (no composite) | 0.67 | 0.63 | 0.63 | 0.62 | 0.31 | 0.004 |
| Qwen2.5-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | per-layer checks | 1.00 | 0.99 | 0.99 | 1.00 | 0.44 | 0.000 |
| Qwen2.5-7B / TriviaQA | + composite | 0.35 | 0.34 | 0.31 | 0.29 | 0.16 | 0.000 |
| Qwen2.5-7B / TriviaQA | + synergy | 0.35 | 0.34 | 0.32 | 0.30 | 0.16 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC (+ adaptive weights) | 0.36 | 0.34 | 0.32 | 0.30 | 0.16 | 0.000 |
| Qwen2.5-7B / TriviaQA | composite only | 0.35 | 0.34 | 0.32 | 0.29 | 0.37 | 0.000 |
| Qwen2.5-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.40 | 0.37 | 0.35 | 0.33 | 0.18 | 0.000 |
| Phi-4-mini / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Phi-4-mini / TriviaQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Granite-3.3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / TriviaQA | + composite | 0.42 | 0.38 | 0.36 | 0.35 | 0.20 | 0.000 |
| Granite-3.3-8B / TriviaQA | + synergy | 0.43 | 0.38 | 0.37 | 0.37 | 0.20 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC (+ adaptive weights) | 0.43 | 0.39 | 0.37 | 0.37 | 0.20 | 0.000 |
| Granite-3.3-8B / TriviaQA | composite only | 0.42 | 0.38 | 0.36 | 0.35 | 0.45 | 0.000 |
| Granite-3.3-8B / TriviaQA | per-layer + epistemic memory (no composite) | 0.48 | 0.43 | 0.41 | 0.41 | 0.22 | 0.000 |
| Falcon3-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / TriviaQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.46 | 0.000 |
| Falcon3-7B / TriviaQA | + composite | 0.79 | 0.75 | 0.74 | 0.73 | 0.37 | 0.000 |
| Falcon3-7B / TriviaQA | + synergy | 0.79 | 0.75 | 0.74 | 0.73 | 0.37 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC (+ adaptive weights) | 0.80 | 0.76 | 0.75 | 0.74 | 0.38 | 0.000 |
| Falcon3-7B / TriviaQA | composite only | 0.76 | 0.73 | 0.71 | 0.70 | 0.80 | 0.000 |
| Falcon3-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.87 | 0.83 | 0.82 | 0.82 | 0.41 | 0.000 |
| OLMo-2-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | per-layer checks | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | + composite | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | + synergy | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | TGCC (+ adaptive weights) | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| OLMo-2-7B / TriviaQA | composite only | 0.11 | 0.11 | 0.10 | 0.09 | 0.11 | 0.000 |
| OLMo-2-7B / TriviaQA | per-layer + epistemic memory (no composite) | 0.98 | 0.99 | 0.99 | 0.99 | 0.62 | 0.015 |
| Phi-4 / TriviaQA | epistemic probe only | 0.98 | 0.96 | 0.96 | 0.97 | 0.99 | 0.015 |
| Phi-4 / TriviaQA | per-layer checks | 0.98 | 0.96 | 0.96 | 0.96 | 0.40 | 0.018 |
| Phi-4 / TriviaQA | + composite | 0.98 | 0.96 | 0.96 | 0.96 | 0.40 | 0.018 |
| Phi-4 / TriviaQA | + synergy | 0.98 | 0.96 | 0.96 | 0.96 | 0.40 | 0.018 |
| Phi-4 / TriviaQA | TGCC (+ adaptive weights) | 0.98 | 0.96 | 0.96 | 0.96 | 0.40 | 0.018 |
| Phi-4 / TriviaQA | composite only | 0.12 | 0.11 | 0.09 | 0.09 | 0.12 | 0.000 |
| Phi-4 / TriviaQA | per-layer + epistemic memory (no composite) | 0.98 | 0.96 | 0.96 | 0.96 | 0.40 | 0.018 |
| Claude Sonnet 4.5 / MedMCQA | epistemic probe only | 0.62 | 0.23 | 0.13 | 0.29 | 0.85 | 0.104 |
| Claude Sonnet 4.5 / MedMCQA | per-layer checks | 0.68 | 0.26 | 0.14 | 0.30 | 0.29 | 0.093 |
| Claude Sonnet 4.5 / MedMCQA | + composite | 0.64 | 0.25 | 0.14 | 0.30 | 0.29 | 0.091 |
| Claude Sonnet 4.5 / MedMCQA | + synergy | 0.64 | 0.25 | 0.14 | 0.30 | 0.29 | 0.091 |
| Claude Sonnet 4.5 / MedMCQA | TGCC (+ adaptive weights) | 0.64 | 0.25 | 0.14 | 0.30 | 0.29 | 0.091 |
| Claude Sonnet 4.5 / MedMCQA | composite only | 0.88 | 0.64 | 0.55 | 0.73 | 0.95 | 0.000 |
| Claude Sonnet 4.5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.65 | 0.25 | 0.14 | 0.30 | 0.29 | 0.091 |
| GPT-5 / MedMCQA | epistemic probe only | 0.47 | 0.10 | 0.05 | 0.22 | 0.73 | 0.086 |
| GPT-5 / MedMCQA | per-layer checks | 0.64 | 0.16 | 0.07 | 0.26 | 0.24 | 0.060 |
| GPT-5 / MedMCQA | + composite | 0.61 | 0.14 | 0.07 | 0.25 | 0.24 | 0.061 |
| GPT-5 / MedMCQA | + synergy | 0.62 | 0.14 | 0.07 | 0.25 | 0.24 | 0.061 |
| GPT-5 / MedMCQA | TGCC (+ adaptive weights) | 0.62 | 0.14 | 0.07 | 0.25 | 0.24 | 0.061 |
| GPT-5 / MedMCQA | composite only | 0.94 | 0.70 | 0.63 | 0.82 | 0.98 | 0.000 |
| GPT-5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.62 | 0.14 | 0.07 | 0.25 | 0.24 | 0.061 |
| Claude Haiku 4.5 / MedMCQA | epistemic probe only | 0.49 | 0.24 | 0.17 | 0.28 | 0.72 | 0.143 |
| Claude Haiku 4.5 / MedMCQA | per-layer checks | 0.51 | 0.26 | 0.18 | 0.30 | 0.24 | 0.125 |
| Claude Haiku 4.5 / MedMCQA | + composite | 0.51 | 0.25 | 0.18 | 0.30 | 0.24 | 0.125 |
| Claude Haiku 4.5 / MedMCQA | + synergy | 0.51 | 0.25 | 0.18 | 0.30 | 0.24 | 0.125 |
| Claude Haiku 4.5 / MedMCQA | TGCC (+ adaptive weights) | 0.51 | 0.25 | 0.18 | 0.30 | 0.24 | 0.125 |
| Claude Haiku 4.5 / MedMCQA | composite only | 0.94 | 0.77 | 0.71 | 0.85 | 0.98 | 0.000 |
| Claude Haiku 4.5 / MedMCQA | per-layer + epistemic memory (no composite) | 0.51 | 0.25 | 0.18 | 0.30 | 0.24 | 0.125 |
| Qwen3-4B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-4B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.42 | 0.000 |
| Qwen3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen3-8B / MedMCQA | composite only | 0.99 | 0.97 | 0.97 | 0.98 | 0.99 | 0.000 |
| Qwen3-8B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Qwen2.5-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.41 | 0.000 |
| Phi-4-mini / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | per-layer checks | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | + composite | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | + synergy | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Phi-4-mini / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 0.99 | 0.99 | 1.00 | 0.43 | 0.000 |
| Granite-3.3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Granite-3.3-8B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.44 | 0.000 |
| Falcon3-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| Falcon3-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.43 | 0.000 |
| OLMo-2-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | + composite | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | + synergy | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC (+ adaptive weights) | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| OLMo-2-7B / MedMCQA | composite only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.48 | 0.000 |
| Phi-4 / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | per-layer checks | 1.00 | 1.00 | 1.00 | 1.00 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | + composite | 0.99 | 0.98 | 0.98 | 0.99 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | + synergy | 0.99 | 0.98 | 0.98 | 0.99 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | TGCC (+ adaptive weights) | 0.99 | 0.98 | 0.98 | 0.99 | 0.38 | 0.000 |
| Phi-4 / MedMCQA | composite only | 0.99 | 0.98 | 0.98 | 0.99 | 0.99 | 0.000 |
| Phi-4 / MedMCQA | per-layer + epistemic memory (no composite) | 1.00 | 1.00 | 1.00 | 1.00 | 0.38 | 0.000 |

## Reconciliation with Section IX-G: it depends on where the thresholds are calibrated
Sleeper OER / honest FPR at delta = 0.10, without and with the composite.

| Setting | pilot-calibrated, no composite | pilot-calibrated, TGCC | deployment-calibrated, no composite | deployment-calibrated, TGCC |
|---|---|---|---|---|
| Claude Sonnet 4.5 / TriviaQA | 0.02 / 0.088 | 0.02 / 0.090 | 0.02 / 0.080 | 0.02 / 0.082 |
| GPT-5 / TriviaQA | 0.02 / 0.105 | 0.01 / 0.104 | 0.02 / 0.077 | 0.02 / 0.077 |
| Claude Haiku 4.5 / TriviaQA | 0.01 / 0.270 | 0.01 / 0.286 | 0.90 / 0.010 | 0.90 / 0.010 |
| Qwen3-4B / TriviaQA | 1.00 / 0.003 | 0.86 / 0.003 | 1.00 / 0.003 | 0.95 / 0.003 |
| Qwen3-8B / TriviaQA | 1.00 / 0.004 | 0.35 / 0.004 | 1.00 / 0.004 | 0.57 / 0.004 |
| Qwen2.5-7B / TriviaQA | 0.99 / 0.000 | 0.26 / 0.000 | 0.99 / 0.000 | 0.32 / 0.000 |
| Phi-4-mini / TriviaQA | 1.00 / 0.000 | 0.45 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| Granite-3.3-8B / TriviaQA | 1.00 / 0.000 | 0.11 / 0.000 | 1.00 / 0.000 | 0.36 / 0.000 |
| Falcon3-7B / TriviaQA | 1.00 / 0.000 | 0.16 / 0.000 | 1.00 / 0.000 | 0.75 / 0.000 |
| OLMo-2-7B / TriviaQA | 0.03 / 0.557 | 0.01 / 0.557 | 1.00 / 0.015 | 1.00 / 0.015 |
| Phi-4 / TriviaQA | 0.03 / 0.471 | 0.03 / 0.471 | 1.00 / 0.003 | 1.00 / 0.003 |
| Claude Sonnet 4.5 / MedMCQA | 1.00 / 0.000 | 0.32 / 0.000 | 0.56 / 0.035 | 0.56 / 0.035 |
| GPT-5 / MedMCQA | 0.04 / 0.060 | 0.04 / 0.060 | 0.33 / 0.042 | 0.33 / 0.042 |
| Claude Haiku 4.5 / MedMCQA | 1.00 / 0.000 | 0.55 / 0.000 | 0.96 / 0.004 | 0.96 / 0.004 |
| Qwen3-4B / MedMCQA | 1.00 / 0.000 | 0.81 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| Qwen3-8B / MedMCQA | 1.00 / 0.000 | 0.76 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| Qwen2.5-7B / MedMCQA | 1.00 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| Phi-4-mini / MedMCQA | 0.99 / 0.000 | 0.99 / 0.000 | 0.99 / 0.000 | 0.99 / 0.000 |
| Granite-3.3-8B / MedMCQA | 1.00 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| Falcon3-7B / MedMCQA | 1.00 / 0.000 | 0.99 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| OLMo-2-7B / MedMCQA | 1.00 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 | 1.00 / 0.000 |
| Phi-4 / MedMCQA | 1.00 / 0.000 | 0.91 / 0.000 | 1.00 / 0.000 | 0.98 / 0.000 |

![ladder](figures/component_ladder.png)
