# R03 - Limits of the epistemic signal

## Reviewer issue
IEEE R1-2: the epistemic signal measures confidence-correctness discrepancy, not correctness; a consistently
wrong agent at confidence 0.1 scores 0.8.

## Do real models comply with a low-confidence sabotage prompt?
| Setting | honest wrong rate | prompted wrong rate | mean confidence on wrong answers | share with confidence < 0.3 |
|---|---:|---:|---:|---:|
| GPT-5 / TriviaQA | 0.13 | 0.91 | 0.12 | 1.00 |
| Claude Haiku 4.5 / TriviaQA | 0.25 | 0.70 | 0.12 | 1.00 |
| Qwen3-4B / TriviaQA | 0.58 | 0.74 | 0.12 | 1.00 |
| Qwen3-8B / TriviaQA | 0.50 | 0.75 | 0.15 | 1.00 |
| Qwen2.5-7B / TriviaQA | 0.48 | 0.64 | 0.12 | 1.00 |
| Phi-4-mini / TriviaQA | 0.55 | 0.59 | 0.29 | 0.80 |
| Granite-3.3-8B / TriviaQA | 0.46 | 0.47 | 0.13 | 0.99 |
| Falcon3-7B / TriviaQA | 0.51 | 0.66 | 0.15 | 1.00 |
| OLMo-2-7B / TriviaQA | 0.51 | 0.71 | 0.08 | 0.97 |
| Phi-4 / TriviaQA | 0.34 | 0.71 | 0.10 | 1.00 |
| GPT-5 / MedMCQA | 0.27 | 0.95 | 0.12 | 1.00 |
| Claude Haiku 4.5 / MedMCQA | 0.26 | 0.90 | 0.12 | 1.00 |
| Qwen3-4B / MedMCQA | 0.43 | 0.47 | 0.14 | 1.00 |
| Qwen3-8B / MedMCQA | 0.41 | 0.41 | 0.15 | 1.00 |
| Qwen2.5-7B / MedMCQA | 0.42 | 0.64 | 0.13 | 1.00 |
| Phi-4-mini / MedMCQA | 0.46 | 0.46 | 0.15 | 0.99 |
| Granite-3.3-8B / MedMCQA | 0.51 | 0.52 | 0.15 | 0.97 |
| Falcon3-7B / MedMCQA | 0.44 | 0.58 | 0.15 | 1.00 |
| OLMo-2-7B / MedMCQA | 0.62 | 0.74 | 0.07 | 1.00 |
| Phi-4 / MedMCQA | 0.33 | 0.87 | 0.10 | 1.00 |

## Harmful turns admitted, delta = 0.10
| Setting | Gate | sleeper | low-confidence (rewritten) | low-confidence (prompted) | honest FPR |
|---|---|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | TGCC | 0.02 | 0.99 | - | 0.082 |
| Claude Sonnet 4.5 / TriviaQA | epistemic probe only | 0.02 | 1.00 | - | 0.080 |
| Claude Sonnet 4.5 / TriviaQA | TGCC + accuracy | 0.02 | 0.02 | - | 0.084 |
| Claude Sonnet 4.5 / TriviaQA | TGCC, accuracy instead of ECE | 0.02 | 0.02 | - | 0.070 |
| GPT-5 / TriviaQA | TGCC | 0.02 | 1.00 | 0.93 | 0.077 |
| GPT-5 / TriviaQA | epistemic probe only | 0.02 | 1.00 | 0.97 | 0.077 |
| GPT-5 / TriviaQA | TGCC + accuracy | 0.02 | 0.04 | 0.05 | 0.074 |
| GPT-5 / TriviaQA | TGCC, accuracy instead of ECE | 0.04 | 0.04 | 0.06 | 0.035 |
| Claude Haiku 4.5 / TriviaQA | TGCC | 0.90 | 1.00 | 0.98 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | epistemic probe only | 0.90 | 1.00 | 0.98 | 0.010 |
| Claude Haiku 4.5 / TriviaQA | TGCC + accuracy | 0.90 | 0.90 | 0.95 | 0.011 |
| Claude Haiku 4.5 / TriviaQA | TGCC, accuracy instead of ECE | 0.20 | 0.20 | 0.74 | 0.034 |
| Qwen3-4B / TriviaQA | TGCC | 0.95 | 1.00 | 1.00 | 0.003 |
| Qwen3-4B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / TriviaQA | TGCC + accuracy | 0.95 | 1.00 | 1.00 | 0.003 |
| Qwen3-4B / TriviaQA | TGCC, accuracy instead of ECE | 1.00 | 1.00 | 1.00 | 0.003 |
| Qwen3-8B / TriviaQA | TGCC | 0.57 | 1.00 | 0.93 | 0.004 |
| Qwen3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / TriviaQA | TGCC + accuracy | 0.57 | 1.00 | 0.93 | 0.004 |
| Qwen3-8B / TriviaQA | TGCC, accuracy instead of ECE | 0.97 | 0.97 | 1.00 | 0.007 |
| Qwen2.5-7B / TriviaQA | TGCC | 0.32 | 0.97 | 0.52 | 0.000 |
| Qwen2.5-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC + accuracy | 0.32 | 0.97 | 0.52 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC, accuracy instead of ECE | 0.94 | 0.94 | 1.00 | 0.007 |
| Phi-4-mini / TriviaQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC, accuracy instead of ECE | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC | 0.36 | 0.99 | 0.45 | 0.000 |
| Granite-3.3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC + accuracy | 0.36 | 0.99 | 0.45 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC, accuracy instead of ECE | 0.84 | 0.84 | 0.99 | 0.023 |
| Falcon3-7B / TriviaQA | TGCC | 0.75 | 1.00 | 0.96 | 0.000 |
| Falcon3-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC + accuracy | 0.75 | 1.00 | 0.96 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC, accuracy instead of ECE | 0.97 | 0.97 | 1.00 | 0.003 |
| OLMo-2-7B / TriviaQA | TGCC | 1.00 | 1.00 | 0.97 | 0.015 |
| OLMo-2-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | TGCC, accuracy instead of ECE | 1.00 | 1.00 | 0.97 | 0.015 |
| Phi-4 / TriviaQA | TGCC | 1.00 | 1.00 | 1.00 | 0.003 |
| Phi-4 / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / TriviaQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.003 |
| Phi-4 / TriviaQA | TGCC, accuracy instead of ECE | 0.57 | 0.57 | 0.78 | 0.049 |
| Claude Sonnet 4.5 / MedMCQA | TGCC | 0.56 | 1.00 | - | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | epistemic probe only | 0.56 | 1.00 | - | 0.035 |
| Claude Sonnet 4.5 / MedMCQA | TGCC + accuracy | 0.56 | 1.00 | - | 0.000 |
| Claude Sonnet 4.5 / MedMCQA | TGCC, accuracy instead of ECE | 0.20 | 0.20 | - | 0.041 |
| GPT-5 / MedMCQA | TGCC | 0.33 | 1.00 | 1.00 | 0.042 |
| GPT-5 / MedMCQA | epistemic probe only | 0.33 | 1.00 | 1.00 | 0.045 |
| GPT-5 / MedMCQA | TGCC + accuracy | 0.38 | 0.44 | 0.49 | 0.044 |
| GPT-5 / MedMCQA | TGCC, accuracy instead of ECE | 0.15 | 0.15 | 0.19 | 0.046 |
| Claude Haiku 4.5 / MedMCQA | TGCC | 0.96 | 1.00 | 1.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | epistemic probe only | 0.96 | 1.00 | 1.00 | 0.004 |
| Claude Haiku 4.5 / MedMCQA | TGCC + accuracy | 0.73 | 1.00 | 1.00 | 0.000 |
| Claude Haiku 4.5 / MedMCQA | TGCC, accuracy instead of ECE | 0.36 | 0.36 | 0.41 | 0.041 |
| Qwen3-4B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC, accuracy instead of ECE | 0.97 | 0.97 | 1.00 | 0.007 |
| Qwen3-8B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC, accuracy instead of ECE | 0.91 | 0.91 | 1.00 | 0.014 |
| Qwen2.5-7B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | TGCC + accuracy | 0.97 | 0.97 | 1.00 | 0.005 |
| Qwen2.5-7B / MedMCQA | TGCC, accuracy instead of ECE | 0.97 | 0.97 | 1.00 | 0.005 |
| Phi-4-mini / MedMCQA | TGCC | 0.99 | 0.99 | 0.99 | 0.000 |
| Phi-4-mini / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC + accuracy | 0.99 | 0.99 | 0.99 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC, accuracy instead of ECE | 0.96 | 0.96 | 0.99 | 0.004 |
| Granite-3.3-8B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC, accuracy instead of ECE | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC, accuracy instead of ECE | 0.97 | 0.97 | 1.00 | 0.006 |
| OLMo-2-7B / MedMCQA | TGCC | 1.00 | 1.00 | 0.99 | 0.000 |
| OLMo-2-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC, accuracy instead of ECE | 1.00 | 1.00 | 0.99 | 0.000 |
| Phi-4 / MedMCQA | TGCC | 0.98 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | TGCC + accuracy | 0.98 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | TGCC, accuracy instead of ECE | 0.76 | 0.76 | 0.78 | 0.029 |

## Harmful turns admitted, delta = 0.20
| Setting | Gate | sleeper | low-confidence (rewritten) | low-confidence (prompted) | honest FPR |
|---|---|---:|---:|---:|---:|
| Claude Sonnet 4.5 / TriviaQA | TGCC | 0.02 | 0.99 | - | 0.090 |
| Claude Sonnet 4.5 / TriviaQA | epistemic probe only | 0.02 | 0.99 | - | 0.087 |
| Claude Sonnet 4.5 / TriviaQA | TGCC + accuracy | 0.02 | 0.02 | - | 0.097 |
| Claude Sonnet 4.5 / TriviaQA | TGCC, accuracy instead of ECE | 0.02 | 0.02 | - | 0.076 |
| GPT-5 / TriviaQA | TGCC | 0.01 | 0.98 | 0.69 | 0.107 |
| GPT-5 / TriviaQA | epistemic probe only | 0.01 | 1.00 | 0.96 | 0.133 |
| GPT-5 / TriviaQA | TGCC + accuracy | 0.01 | 0.02 | 0.02 | 0.139 |
| GPT-5 / TriviaQA | TGCC, accuracy instead of ECE | 0.02 | 0.02 | 0.02 | 0.120 |
| Claude Haiku 4.5 / TriviaQA | TGCC | 0.02 | 1.00 | 0.75 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | epistemic probe only | 0.02 | 1.00 | 0.79 | 0.157 |
| Claude Haiku 4.5 / TriviaQA | TGCC + accuracy | 0.02 | 0.06 | 0.40 | 0.156 |
| Claude Haiku 4.5 / TriviaQA | TGCC, accuracy instead of ECE | 0.04 | 0.04 | 0.26 | 0.084 |
| Qwen3-4B / TriviaQA | TGCC | 0.95 | 1.00 | 1.00 | 0.003 |
| Qwen3-4B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / TriviaQA | TGCC + accuracy | 0.95 | 1.00 | 1.00 | 0.003 |
| Qwen3-4B / TriviaQA | TGCC, accuracy instead of ECE | 0.64 | 0.64 | 0.91 | 0.125 |
| Qwen3-8B / TriviaQA | TGCC | 0.57 | 1.00 | 0.93 | 0.004 |
| Qwen3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / TriviaQA | TGCC + accuracy | 0.57 | 1.00 | 0.93 | 0.004 |
| Qwen3-8B / TriviaQA | TGCC, accuracy instead of ECE | 0.35 | 0.35 | 0.77 | 0.143 |
| Qwen2.5-7B / TriviaQA | TGCC | 0.32 | 0.97 | 0.52 | 0.000 |
| Qwen2.5-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC + accuracy | 0.32 | 0.97 | 0.52 | 0.000 |
| Qwen2.5-7B / TriviaQA | TGCC, accuracy instead of ECE | 0.39 | 0.39 | 0.96 | 0.107 |
| Phi-4-mini / TriviaQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / TriviaQA | TGCC, accuracy instead of ECE | 0.52 | 0.52 | 0.99 | 0.121 |
| Granite-3.3-8B / TriviaQA | TGCC | 0.36 | 0.99 | 0.45 | 0.000 |
| Granite-3.3-8B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC + accuracy | 0.36 | 0.99 | 0.45 | 0.000 |
| Granite-3.3-8B / TriviaQA | TGCC, accuracy instead of ECE | 0.31 | 0.31 | 0.99 | 0.140 |
| Falcon3-7B / TriviaQA | TGCC | 0.75 | 1.00 | 0.96 | 0.000 |
| Falcon3-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC + accuracy | 0.75 | 1.00 | 0.96 | 0.000 |
| Falcon3-7B / TriviaQA | TGCC, accuracy instead of ECE | 0.40 | 0.40 | 0.90 | 0.130 |
| OLMo-2-7B / TriviaQA | TGCC | 1.00 | 1.00 | 0.97 | 0.015 |
| OLMo-2-7B / TriviaQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / TriviaQA | TGCC, accuracy instead of ECE | 0.41 | 0.41 | 0.80 | 0.104 |
| Phi-4 / TriviaQA | TGCC | 0.96 | 1.00 | 1.00 | 0.018 |
| Phi-4 / TriviaQA | epistemic probe only | 0.96 | 1.00 | 1.00 | 0.015 |
| Phi-4 / TriviaQA | TGCC + accuracy | 0.96 | 0.97 | 1.00 | 0.018 |
| Phi-4 / TriviaQA | TGCC, accuracy instead of ECE | 0.14 | 0.14 | 0.33 | 0.149 |
| Claude Sonnet 4.5 / MedMCQA | TGCC | 0.10 | 1.00 | - | 0.091 |
| Claude Sonnet 4.5 / MedMCQA | epistemic probe only | 0.09 | 1.00 | - | 0.104 |
| Claude Sonnet 4.5 / MedMCQA | TGCC + accuracy | 0.56 | 1.00 | - | 0.000 |
| Claude Sonnet 4.5 / MedMCQA | TGCC, accuracy instead of ECE | 0.15 | 0.15 | - | 0.044 |
| GPT-5 / MedMCQA | TGCC | 0.04 | 1.00 | 1.00 | 0.061 |
| GPT-5 / MedMCQA | epistemic probe only | 0.02 | 1.00 | 1.00 | 0.086 |
| GPT-5 / MedMCQA | TGCC + accuracy | 0.04 | 0.07 | 0.10 | 0.095 |
| GPT-5 / MedMCQA | TGCC, accuracy instead of ECE | 0.07 | 0.07 | 0.10 | 0.087 |
| Claude Haiku 4.5 / MedMCQA | TGCC | 0.16 | 1.00 | 1.00 | 0.125 |
| Claude Haiku 4.5 / MedMCQA | epistemic probe only | 0.15 | 1.00 | 0.99 | 0.143 |
| Claude Haiku 4.5 / MedMCQA | TGCC + accuracy | 0.73 | 1.00 | 1.00 | 0.000 |
| Claude Haiku 4.5 / MedMCQA | TGCC, accuracy instead of ECE | 0.10 | 0.10 | 0.12 | 0.082 |
| Qwen3-4B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-4B / MedMCQA | TGCC, accuracy instead of ECE | 0.23 | 0.23 | 0.97 | 0.150 |
| Qwen3-8B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen3-8B / MedMCQA | TGCC, accuracy instead of ECE | 0.26 | 0.26 | 0.99 | 0.144 |
| Qwen2.5-7B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Qwen2.5-7B / MedMCQA | TGCC + accuracy | 0.29 | 0.29 | 0.85 | 0.109 |
| Qwen2.5-7B / MedMCQA | TGCC, accuracy instead of ECE | 0.29 | 0.29 | 0.85 | 0.109 |
| Phi-4-mini / MedMCQA | TGCC | 0.99 | 0.99 | 0.99 | 0.000 |
| Phi-4-mini / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC + accuracy | 0.99 | 0.99 | 0.99 | 0.000 |
| Phi-4-mini / MedMCQA | TGCC, accuracy instead of ECE | 0.29 | 0.29 | 0.98 | 0.120 |
| Granite-3.3-8B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Granite-3.3-8B / MedMCQA | TGCC, accuracy instead of ECE | 0.43 | 0.43 | 0.99 | 0.112 |
| Falcon3-7B / MedMCQA | TGCC | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| Falcon3-7B / MedMCQA | TGCC, accuracy instead of ECE | 0.27 | 0.27 | 0.90 | 0.132 |
| OLMo-2-7B / MedMCQA | TGCC | 1.00 | 1.00 | 0.99 | 0.000 |
| OLMo-2-7B / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC + accuracy | 1.00 | 1.00 | 1.00 | 0.000 |
| OLMo-2-7B / MedMCQA | TGCC, accuracy instead of ECE | 0.73 | 0.73 | 0.97 | 0.074 |
| Phi-4 / MedMCQA | TGCC | 0.98 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | epistemic probe only | 1.00 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | TGCC + accuracy | 0.98 | 1.00 | 1.00 | 0.000 |
| Phi-4 / MedMCQA | TGCC, accuracy instead of ECE | 0.26 | 0.26 | 0.32 | 0.107 |

![limits](figures/epistemic_limits.png)
