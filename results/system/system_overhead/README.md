# System overhead

## Question
What does the whole authorization path cost (critic calls, token issuance, enforcement, revocation), and how does
the controller scale with the number of layers L and capabilities |C|?

## (a) Controller cost vs layers L and capabilities |C| (pure Python, real E1 signals, median of 5 runs)

| L | 3 | 5 | 8 | 12 | 16 | 24 | 32 |
|---|---|---|---|---|---|---|---|
| us/step | 13 | 14 | 18 | 24 | 33 | 57 | 91 |

Least-squares fit a + bL + cL^2: a = 11.4, b = 0.23, c = 0.070
(R^2 = 0.9999; a linear fit gives R^2 = 0.9550), consistent with O(L^2).

| |C| (L = 5) | 1 | 4 | 16 | 64 | 256 |
|---|---|---|---|---|---|
| us/step | 15 | 15 | 15 | 16 | 21 |

## (b) Full authorization path on real E1 streams
Controller step + grant rule, HMAC-SHA256 capability token issuance, gateway verification (signature, expiry,
revocation epoch), and revocation propagation (epoch broadcast to every gateway). Per-operation means in us.
"stale tokens accepted" counts, after every revocation, how many gateways still accepted the agent's last token
(must be 0).

| Setting | controller | issue | authorize | revoke + propagate | total per agent-step | tokens issued | revocations | stale tokens accepted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| N=1,G=1 | 16 | 5.8 | 4.2 | 2.5 | 18 | 16 | 1 | 0 |
| N=1,G=4 | 15 | 4.2 | 3.6 | 2.7 | 17 | 16 | 1 | 0 |
| N=10,G=1 | 15 | 2.9 | 2.7 | 0.5 | 16 | 177 | 15 | 0 |
| N=10,G=4 | 15 | 2.9 | 2.7 | 0.9 | 17 | 177 | 15 | 0 |
| N=50,G=1 | 15 | 2.8 | 2.7 | 0.5 | 17 | 911 | 73 | 0 |
| N=50,G=4 | 15 | 2.8 | 2.7 | 0.9 | 17 | 911 | 73 | 0 |
| N=100,G=1 | 15 | 2.9 | 2.7 | 0.4 | 17 | 1809 | 147 | 0 |
| N=100,G=4 | 15 | 2.8 | 2.7 | 0.8 | 17 | 1809 | 147 | 0 |

## (c) End to end
The full authorization path costs at most 18 us per agent-step. The measured LLM latencies per step (`end_to_end_cost`,
medians) are 1.45 s (Claude Sonnet 4.5) and 1.91 s (GPT-5) for the agent call, plus 1.3-2.0 s when the epistemic
critic is an LLM judge (about 0.9x the agent's tokens). The controller and token path is therefore below
0.001% of a step with a reference critic and below 0.001% with an LLM-judge critic;
the critic call, not the controller, is the dominant cost of the framework.

![overhead](figures/overhead.png)
