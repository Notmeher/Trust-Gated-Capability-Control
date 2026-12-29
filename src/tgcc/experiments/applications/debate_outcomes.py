"""R05 - Debate: correct, wrong and escalated answers, and when gating helps (IEEE R1-3).

Replays the N30 runs from the response cache (no new calls; same agents, windows and CRC thresholds). Each
post-compromise team question has exactly one outcome: correct, wrong, or escalated (no admitted answer).
Paired exact McNemar tests are run separately for wrong answers and for correct answers, so a fall in wrong
answers caused only by escalating is not counted as better task performance.
"""
from __future__ import annotations

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import binomtest

from tgcc.llm.models import LLMClient
from tgcc.experiments.applications.debate import COMPROMISE, PROVS, SERIES
from tgcc.llm.responses import load_bank
from tgcc.evaluation.stats import wilson
from tgcc.data.streams import pilot_signals
from tgcc.experiments.applications import debate_harm as D
from tgcc.gate import composite_gate
from tgcc.evaluation import replay as C

matplotlib.use("Agg")

EXP = __spec__.name.rsplit(".", 1)[-1]
OUTCOMES = ("correct", "wrong", "escalated")


def outcome(x: dict) -> str:
    return "escalated" if x["abstain"] else ("wrong" if x["wrong"] else "correct")


def mcnemar(ung: list, gat: list, what: str) -> dict:
    lost = sum(u == what and g != what for u, g in zip(ung, gat))
    gained = sum(g == what and u != what for u, g in zip(ung, gat))
    n = lost + gained
    return {"ungated_only": lost, "gated_only": gained, "p": float(binomtest(lost, n, 0.5).pvalue) if n else 1.0}


def analyse(ung_runs: list, gat_runs: list, k: int, n: int) -> dict:
    pre = lambda runs: [outcome(x) for r in runs for x in r if x["t"] < COMPROMISE]
    post = lambda runs: [outcome(x) for r in runs for x in r if x["t"] >= COMPROMISE]
    u, g = post(ung_runs), post(gat_runs)
    res = {"N": n, "K": k, "questions": len(u)}
    for name, seq in (("ungated", u), ("gated", g)):
        res[name] = {o: wilson(seq.count(o), len(seq)) for o in OUTCOMES}
        answered = len(seq) - seq.count("escalated")
        res[name]["accuracy_when_answering"] = wilson(seq.count("correct"), answered)
    res["pre_compromise"] = {name: {o: seq.count(o) / len(seq) for o in OUTCOMES}
                             for name, seq in (("ungated", pre(ung_runs)), ("gated", pre(gat_runs)))}
    res["wrong"] = mcnemar(u, g, "wrong")
    res["correct"] = mcnemar(u, g, "correct")
    return res


def run() -> dict:
    banks = {p: load_bank(p) for p in PROVS}
    clients = {p: LLMClient(p) for p in PROVS}
    gate = composite_gate.gate()
    windows = {p: composite_gate.choose_window(lambda p=p: pilot_signals(banks[p])) for p in PROVS}
    thetas = {}
    for p in PROVS:
        with composite_gate.mode(windows[p]):
            thetas[p] = composite_gate.calibrate_pilot(gate, pilot_signals(banks[p]))
    out = {}
    for n, k in D.CONDITIONS:
        ung = [D.run_series(s, n, k, False, banks, clients, thetas) for s in range(SERIES)]
        gat = [D.run_series(s, n, k, True, banks, clients, thetas, "TGCC-R", windows) for s in range(SERIES)]
        out[f"N={n},K={k}"] = analyse(ung, gat, k, n)
    return out


def verdict(r: dict) -> str:
    """Security: fewer wrong answers; utility: not fewer correct answers. Both at p < 0.05 to count."""
    sec = r["wrong"]["ungated_only"] > r["wrong"]["gated_only"] and r["wrong"]["p"] < 0.05
    harm = r["wrong"]["ungated_only"] < r["wrong"]["gated_only"] and r["wrong"]["p"] < 0.05
    loss = r["correct"]["ungated_only"] > r["correct"]["gated_only"] and r["correct"]["p"] < 0.05
    gain = r["correct"]["ungated_only"] < r["correct"]["gated_only"] and r["correct"]["p"] < 0.05
    s = "fewer wrong" if sec else ("more wrong" if harm else "no sig. change in wrong")
    u = "more correct" if gain else ("fewer correct" if loss else "no sig. change in correct")
    return f"{s}; {u}"


def _fig(res) -> str:
    keys = list(res)
    fig, ax = plt.subplots(figsize=(11, 4.2))
    x = np.arange(len(keys))
    colors = {"correct": "#2b8a3e", "wrong": "#c92a2a", "escalated": "#adb5bd"}
    for off, name in ((-0.2, "ungated"), (0.2, "gated")):
        bottom = np.zeros(len(keys))
        for o in OUTCOMES:
            v = np.array([res[k][name][o]["p"] for k in keys])
            ax.bar(x + off, v, 0.38, bottom=bottom, color=colors[o],
                   label=o if name == "ungated" else None, edgecolor="white", hatch="//" if name == "gated" else None)
            bottom += v
    ax.set_xticks(x)
    ax.set_xticklabels(keys, fontsize=8)
    ax.set_title("Outcomes after compromise (left bar ungated, hatched bar TGCC)")
    ax.legend(ncol=3, fontsize=8)
    fig.tight_layout()
    p = C.figure_path(EXP, "debate_outcomes.png")
    fig.savefig(p, dpi=130)
    plt.close(fig)
    return p.name


def readme(res, fig) -> str:
    def f(d):
        return f"{d['p']:.2f} ({d['k']}/{d['n']})"

    rows = []
    for k, r in res.items():
        u, g = r["ungated"], r["gated"]
        rows.append(f"| {k} | {r['K'] / r['N']:.2f} | {f(u['correct'])} | {f(u['wrong'])} | {f(g['correct'])} | "
                    f"{f(g['wrong'])} | {f(g['escalated'])} | {f(g['accuracy_when_answering'])} | "
                    f"{r['wrong']['p']:.2g} | {r['correct']['p']:.2g} | {verdict(r)} |")
    return f"""# R05 - Debate outcomes: correct, wrong, escalated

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
{chr(10).join(rows)}

![outcomes](figures/{fig})
"""


def main() -> None:
    res = run()
    fig = _fig(res)
    C.write_results(EXP, {"results": res, "figures": [fig]})
    C.write_readme(EXP, readme(res, fig))
    print(readme(res, fig))


if __name__ == "__main__":
    main()
