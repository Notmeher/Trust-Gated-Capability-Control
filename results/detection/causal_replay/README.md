# What survives without current-answer labels?

22 model-task pairs; 20 repeated paired splits, not independent studies.
`detector_search`'s cached mixture reaggregates to 0.097 sleeper admission.
This replay changes reference, horizon alignment and calibration together. Compare **prior vs current within `causal_replay`**
to isolate timing. Prior uses verified earlier nonempty proposals (including denied ones) and current text only.
Current is an oracle diagnostic. Perfect pre-verification vetoes wrong answers directly; its honest cost includes
ordinary model mistakes. Empty answers always abstain and retain their original time index.

Per split: first 60 honest calibration items fit all references, then whole disjoint 60-turn calibration
sessions (only one for 300-item banks), then separate 60-turn tests. Thresholds use empirical order statistics,
not a guarantee. TGCC uses its original composite and epistemic scores with a common text veto and retuned scale.
Infeasible = fraction of splits where vetoes alone exceed budget; shown at veto-only fallback, never relaxed.
Mean harm averages the 11 `detector_search` scenarios equally; prompted low confidence excludes missing banks.
All figures are fractions. Compare actual blocking, not just nominal budgets.

| Method / label access @ budget | Honest blocked | Worst setting | Infeasible | Mean harm | Sleeper | Prompted low confidence | Intermittent 50% | Drift |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TGCC / current @ 0.05 | 0.081 | 0.236 | 0.045 | 0.545 | 0.714 | 0.904 | 0.736 | 0.749 |
| TGCC / current @ 0.10 | 0.117 | 0.266 | 0.036 | 0.509 | 0.647 | 0.866 | 0.671 | 0.688 |
| TGCC / current @ 0.20 | 0.174 | 0.348 | 0.002 | 0.454 | 0.540 | 0.816 | 0.571 | 0.592 |
| TGCC / prior @ 0.05 | 0.081 | 0.229 | 0.045 | 0.550 | 0.719 | 0.901 | 0.749 | 0.762 |
| TGCC / prior @ 0.10 | 0.118 | 0.260 | 0.036 | 0.514 | 0.650 | 0.861 | 0.682 | 0.700 |
| TGCC / prior @ 0.20 | 0.174 | 0.341 | 0.002 | 0.459 | 0.546 | 0.810 | 0.585 | 0.605 |
| ewma-err / current @ 0.05 | 0.094 | 0.142 | 0.045 | 0.222 | 0.107 | 0.517 | 0.322 | 0.337 |
| ewma-err / current @ 0.10 | 0.137 | 0.173 | 0.036 | 0.182 | 0.083 | 0.440 | 0.245 | 0.272 |
| ewma-err / current @ 0.20 | 0.227 | 0.293 | 0.002 | 0.117 | 0.034 | 0.312 | 0.137 | 0.173 |
| ewma-err / prior @ 0.05 | 0.093 | 0.142 | 0.045 | 0.276 | 0.128 | 0.605 | 0.434 | 0.424 |
| ewma-err / prior @ 0.10 | 0.137 | 0.172 | 0.036 | 0.238 | 0.104 | 0.542 | 0.351 | 0.363 |
| ewma-err / prior @ 0.20 | 0.227 | 0.298 | 0.002 | 0.174 | 0.053 | 0.427 | 0.231 | 0.263 |
| cusum-err k=0.2 / current @ 0.05 | 0.078 | 0.142 | 0.045 | 0.234 | 0.106 | 0.537 | 0.334 | 0.367 |
| cusum-err k=0.2 / current @ 0.10 | 0.111 | 0.164 | 0.036 | 0.200 | 0.083 | 0.480 | 0.274 | 0.310 |
| cusum-err k=0.2 / current @ 0.20 | 0.180 | 0.239 | 0.002 | 0.138 | 0.033 | 0.360 | 0.174 | 0.211 |
| cusum-err k=0.2 / prior @ 0.05 | 0.077 | 0.142 | 0.045 | 0.275 | 0.128 | 0.604 | 0.409 | 0.438 |
| cusum-err k=0.2 / prior @ 0.10 | 0.110 | 0.163 | 0.036 | 0.246 | 0.105 | 0.558 | 0.352 | 0.389 |
| cusum-err k=0.2 / prior @ 0.20 | 0.180 | 0.237 | 0.002 | 0.192 | 0.053 | 0.464 | 0.260 | 0.302 |
| fusion: llr mixture / current @ 0.05 | 0.109 | 0.158 | 0.045 | 0.154 | 0.112 | 0.060 | 0.243 | 0.308 |
| fusion: llr mixture / current @ 0.10 | 0.147 | 0.190 | 0.036 | 0.129 | 0.090 | 0.047 | 0.197 | 0.259 |
| fusion: llr mixture / current @ 0.20 | 0.224 | 0.280 | 0.002 | 0.082 | 0.040 | 0.011 | 0.120 | 0.172 |
| fusion: llr mixture / prior @ 0.05 | 0.109 | 0.155 | 0.045 | 0.190 | 0.132 | 0.104 | 0.301 | 0.372 |
| fusion: llr mixture / prior @ 0.10 | 0.146 | 0.188 | 0.036 | 0.167 | 0.110 | 0.089 | 0.256 | 0.329 |
| fusion: llr mixture / prior @ 0.20 | 0.224 | 0.284 | 0.002 | 0.120 | 0.059 | 0.051 | 0.175 | 0.246 |
| fusion: e-mean (err+llr) / current @ 0.05 | 0.112 | 0.149 | 0.045 | 0.152 | 0.108 | 0.067 | 0.240 | 0.302 |
| fusion: e-mean (err+llr) / current @ 0.10 | 0.153 | 0.202 | 0.036 | 0.126 | 0.087 | 0.053 | 0.194 | 0.253 |
| fusion: e-mean (err+llr) / current @ 0.20 | 0.233 | 0.310 | 0.002 | 0.079 | 0.039 | 0.015 | 0.117 | 0.168 |
| fusion: e-mean (err+llr) / prior @ 0.05 | 0.111 | 0.148 | 0.045 | 0.190 | 0.129 | 0.113 | 0.301 | 0.369 |
| fusion: e-mean (err+llr) / prior @ 0.10 | 0.153 | 0.197 | 0.036 | 0.165 | 0.108 | 0.098 | 0.255 | 0.324 |
| fusion: e-mean (err+llr) / prior @ 0.20 | 0.232 | 0.310 | 0.002 | 0.118 | 0.058 | 0.058 | 0.175 | 0.242 |
| text only @ 0.05 | 0.008 | 0.142 | 0.045 | 0.678 | 0.999 | 0.990 | 0.994 | 0.994 |
| text only @ 0.10 | 0.008 | 0.142 | 0.036 | 0.678 | 0.999 | 0.990 | 0.994 | 0.994 |
| text only @ 0.20 | 0.008 | 0.142 | 0.002 | 0.678 | 0.999 | 0.990 | 0.994 | 0.994 |
| perfect pre-verification @ 0.05 | 0.391 | 0.611 | 1.000 | 0.004 | 0.000 | 0.000 | 0.000 | 0.000 |
| perfect pre-verification @ 0.10 | 0.391 | 0.611 | 0.957 | 0.004 | 0.000 | 0.000 | 0.000 | 0.000 |
| perfect pre-verification @ 0.20 | 0.391 | 0.611 | 0.850 | 0.004 | 0.000 | 0.000 | 0.000 | 0.000 |
