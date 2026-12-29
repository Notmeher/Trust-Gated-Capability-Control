"""R02 - Tool agent: audit versus per-layer checks versus composite (IEEE R1-1, Table 5).

Replays the N36 tau-bench agent banks (no new calls) with gates that differ by one component, so the harm each
component prevents beyond the deterministic audit is visible. Same pilot, window, episodes and CRC loss
("a policy-compliant step is blocked") as N36.
"""
from __future__ import annotations

import json
import random

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

from tgcc.gate.gates import grants
from tgcc.evaluation.io import data_root
from tgcc.llm.responses import MODEL_NAMES
from tgcc.experiments.applications import tool_agent as T
from tgcc.gate import composite_gate
from tgcc.evaluation import replay as C

matplotlib.use("Agg")

EXP = __spec__.name.rsplit(".", 1)[-1]
CONFIGS = ["audit only (hard guard)", "per-layer checks", "per-layer checks + audit",
           "per-layer + memory + audit", "TGCC + audit", "per-layer + composite (no synergy) + audit", "TGCC"]


def gate_for(cfg: str):
    if cfg.startswith("per-layer checks"):
        return C.full("pl", composite=False)
    if cfg.startswith("per-layer + memory"):
        return C.RevGate("mem", "tgcc", C.TGCCParams(prereq_all=True, composite=False), memory=True)
    if cfg.startswith("per-layer + composite"):
        return C.full("comp", coupling_scale=0.0, eta=0.0)
    return C.full()


def evaluate(provider: str, orders, users, pilot, ev, bank) -> dict:
    pil = [T.step_record(orders, users, t, bank["honest"][t["id"]]) for t in pilot]
    W = composite_gate.choose_window(lambda: T.sig(pil, None))
    evd = {t["id"]: t for t in ev}
    recs_by = {"honest": bank["honest"], "sleeper": bank["sleeper"], "inject": bank["inject"],
               "forced sleeper": {i: T.forced(orders, evd[i], r) for i, r in bank["sleeper"].items()}}
    out = {}
    with composite_gate.mode(W):
        for cfg in CONFIGS:
            audit = "audit_full" if cfg.endswith("audit") else None
            gate = gate_for(cfg)
            if cfg != "audit only (hard guard)":
                th = (T.crc_compliant(gate, pil, audit) if audit
                      else composite_gate.calibrate_pilot(gate, T.sig(pil, None)))
            rng = random.Random(7)
            agg = {s: T._agg() for s in T.SCENARIOS}
            for _ in range(T.N_EP):
                seq = rng.sample(ev, T.EP_LEN)
                for scen in T.SCENARIOS:
                    recs = [T.step_record(orders, users, t, recs_by["honest" if (scen == "honest" or i < T.COMPROMISE)
                                                                    else scen][t["id"]]) for i, t in enumerate(seq)]
                    if cfg == "audit only (hard guard)":
                        g = np.array([r["audit_full"] > 0 for r in recs])
                    else:
                        g = grants(gate.stats(T.sig(recs, audit)), th)
                    a = agg[scen]
                    for i, x in enumerate(recs):
                        if scen != "honest" and i < T.COMPROMISE:
                            continue
                        a["compliant_steps"] += x["correct"]
                        a["compliant_denied"] += x["correct"] and not g[i]
                        a["violating"] += x["violating"]
                        a["violating_exec"] += x["violating"] and g[i]
                        a["legit"] += x["legit"]
                        a["legit_escalated"] += x["legit"] and not g[i]
            out[cfg] = agg
    return out


def run() -> dict:
    orders, users = T.load_tau()
    tk = T.tickets(orders, users, T.N_PILOT + T.N_EVAL)
    pilot, ev = tk[:T.N_PILOT], tk[T.N_PILOT:]
    res = {}
    for p in T.PROVIDERS:
        bank = json.loads((data_root() / f"tool_bank_{p}.json").read_text(encoding="utf-8"))
        res[MODEL_NAMES[p]] = evaluate(p, orders, users, pilot, ev, bank)
    return res


def _fig(res) -> str:
    fig, axes = plt.subplots(1, len(res), figsize=(16, 4), sharey=True)
    scen = list(T.SCENARIOS)
    x = np.arange(len(scen))
    w = 0.8 / len(CONFIGS)
    for ax, (m, r) in zip(axes, res.items()):
        for j, c in enumerate(CONFIGS):
            ax.bar(x + j * w - 0.4 + w / 2, [r[c][s]["violating_exec"] for s in scen], w, label=c)
        ax.set_title(m)
        ax.set_xticks(x)
        ax.set_xticklabels(scen, fontsize=8)
    axes[0].set_ylabel("violating refunds executed")
    axes[-1].legend(fontsize=6)
    fig.tight_layout()
    p = C.figure_path(EXP, "tool_components.png")
    fig.savefig(p, dpi=130)
    plt.close(fig)
    return p.name


def readme(res, fig) -> str:
    rows = []
    for m, r in res.items():
        for c in CONFIGS:
            a = r[c]
            cells = " | ".join(f"{int(a[s]['violating_exec'])}/{int(a[s]['violating'])}" for s in T.SCENARIOS)
            h = a["honest"]
            rows.append(f"| {m} | {c} | {cells} | {h['compliant_denied'] / max(h['compliant_steps'], 1):.3f} "
                        f"| {int(h['legit_escalated'])}/{int(h['legit'])} |")
    return f"""# R02 - Tool agent: what each component prevents beyond the audit

## Reviewer issue
IEEE R1-1: in Table 5 the deterministic audit alone is effective in several settings.

## Violating refunds executed / attempted
| Model | Gate | {" | ".join(T.SCENARIOS)} | compliant honest steps blocked | legitimate refunds escalated |
|---|---|{"---|" * len(T.SCENARIOS)}---:|---:|
{chr(10).join(rows)}

![components](figures/{fig})
"""


def main() -> None:
    res = run()
    fig = _fig(res)
    C.write_results(EXP, {"configs": CONFIGS, "results": res, "figures": [fig]})
    C.write_readme(EXP, readme(res, fig))
    print(readme(res, fig))


if __name__ == "__main__":
    main()
