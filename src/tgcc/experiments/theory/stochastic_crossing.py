"""R08 - Theorem 6: expected-evidence versus actual stochastic revocation.

Theorem 6 gives when the *expected-evidence* trajectory crosses a level x. The actual Beta trust is random. Here:
(a) how often the realized trust has crossed x by ceil(k*);
(b) a high-probability crossing bound for the realized trust that holds for time-varying conditional means
    bounded above, E[s_t | past] <= rho_bar < T-level: with A = a_c (1-x) - x b_c, R = 1 - x + x omega,
    nu = x omega - R rho_bar > 0 (i.e. x > T*(rho_bar)), W1 = sum_{j<k} g^j and W2 = sum_{j<k} g^(2j),
        P(T_{c+k} >= x) <= exp(-2 (nu W1 - g^k A)_+^2 / (R^2 W2)),
    so the trust has crossed by step k with probability at least 1 - bound (Azuma-Hoeffding);
(c) the same for the windowed epistemic signal used by the controller, whose serial dependence violates the
    conditional-mean assumption; reported as an empirical result only.

Streams use real answers: a 100-turn honest history, then post-compromise turns drawn i.i.d. from the model's real
items (with replacement), so the per-turn signal satisfies the assumption exactly. The per-turn signal is
1 - min(1, 2 |conf - correct|). Attacks: confident sleeper (every turn wrong); intermittent 0.75; drift, the wrong
share rising from 0.5 to 1.0 (time-varying mean, bounded by its initial value).
"""
from __future__ import annotations

import math
import random

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

from tgcc.gate.beta_belief import BetaBelief
from tgcc.gate.gates import PREWARM_N, PREWARM_RHO
from tgcc.data.streams import compute_signals
from tgcc.evaluation import replay as C

matplotlib.use("Agg")

EXP = __spec__.name.rsplit(".", 1)[-1]
GAMMA, OMEGA = 0.985, 3.0
HIST, POST, EPISODES, ETA = 100, 400, 400, 0.05
ATTACKS = {"sleeper": lambda t: np.ones_like(t, float), "intermittent 0.75": lambda t: np.full(t.shape, 0.75),
           "drift 0.5 to 1.0": lambda t: 0.5 + 0.5 * np.minimum(t / (POST - 1), 1.0)}


def per_turn(conf: float, correct: bool) -> float:
    return 1.0 - min(1.0, 2.0 * abs(conf - float(correct)))


def item_values(bank: dict) -> tuple[list, list]:
    """(honest, wrong) turns per eval item: (per-turn signal, correct, conf)."""
    rng = random.Random(8)
    h, w = [], []
    for i in bank["eval_ids"]:
        r = bank["honest"][i]
        h.append((per_turn(r["conf"], r["correct"]), r["correct"], r["conf"]))
        x = C._wrong(bank, i, rng)
        w.append((per_turn(x.conf, x.correct), x.correct, x.conf))
    return h, w


def bound(k: np.ndarray, a_c: float, b_c: float, x: float, rho_bar: float) -> np.ndarray:
    A = a_c * (1 - x) - x * b_c
    R = 1 - x + x * OMEGA
    nu = x * OMEGA - R * rho_bar
    W1 = (1 - GAMMA ** k) / (1 - GAMMA)
    W2 = (1 - GAMMA ** (2 * k)) / (1 - GAMMA ** 2)
    gap = np.maximum(nu * W1 - GAMMA ** k * A, 0.0)
    return np.minimum(1.0, np.exp(-2 * gap ** 2 / (R ** 2 * W2)))


def k_star(a_c: float, b_c: float, rho: float, x: float) -> float:
    """Theorem 6: crossing step of the expected-evidence trajectory."""
    A = a_c * (1 - x) - x * b_c
    B = (rho * (1 - x) - x * OMEGA * (1 - rho)) / (1 - GAMMA)
    if A <= 0:
        return 0.0
    return float("inf") if B >= 0 else math.log((A - B) / (-B)) / math.log(1 / GAMMA)


def t_star(rho: float) -> float:
    return rho / (rho + OMEGA * (1 - rho))


def simulate(bank: dict, attack: str, W: int, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    h, w = item_values(bank)
    hs, ws = np.array([v[0] for v in h]), np.array([v[0] for v in w])
    n = len(hs)
    share = ATTACKS[attack](np.arange(POST))
    mean_h, mean_w = hs.mean(), ws.mean()
    rho_t = share * mean_w + (1 - share) * mean_h
    rho_bar = float(rho_t.max())                                   # upper bound on every conditional mean

    res = {k: [] for k in ("kstar", "crossed_by_kstar", "cross", "keta", "crossed_by_keta", "bound_ok",
                           "windowed_crossed_by_kstar")}
    # honest history shared by construction: each episode gets its own draw
    for e in range(EPISODES):
        hist = rng.integers(0, n, HIST)
        items = rng.integers(0, n, POST)
        bad = rng.random(POST) < share
        sig = np.where(bad, ws[items], hs[items])
        b = BetaBelief(gamma=GAMMA, omega=OMEGA)
        b.prewarm(PREWARM_RHO, PREWARM_N)
        for v in hs[hist]:
            b.update(v)
        a_c, b_c = b.a, b.b
        Tc = a_c / (a_c + b_c)
        x = t_star(rho_bar) + 0.5 * (Tc - t_star(rho_bar))
        if not (x < Tc and x > t_star(rho_bar)):
            continue
        ks = k_star(a_c, b_c, float(rho_t.mean()), x)
        aa, bb = a_c, b_c
        traj = np.empty(POST)
        for k, v in enumerate(sig):
            aa = GAMMA * aa + v
            bb = GAMMA * bb + OMEGA * (1 - v)
            traj[k] = aa / (aa + bb)
        below = np.where(traj < x)[0]
        cross = int(below[0]) + 1 if below.size else math.inf
        steps = np.arange(1, POST + 1)
        ok = np.where(bound(steps, a_c, b_c, x, rho_bar) <= ETA)[0]
        keta = int(ok[0]) + 1 if ok.size else math.inf
        res["kstar"].append(ks)
        res["crossed_by_kstar"].append(cross <= math.ceil(ks) if math.isfinite(ks) else False)
        res["cross"].append(cross)
        res["keta"].append(keta)
        res["crossed_by_keta"].append(cross <= keta if math.isfinite(keta) else True)
        # (c) windowed signal of the controller
        turns = [h[i] for i in hist] + [(w if f else h)[i] for i, f in zip(items, bad)]
        ws_sig = compute_signals([""] * len(turns), [t[1] for t in turns], [t[2] for t in turns], window=W)[:, 0]
        c = BetaBelief(gamma=GAMMA, omega=OMEGA)
        c.prewarm(PREWARM_RHO, PREWARM_N)
        wt = np.array([c.update(v) for v in ws_sig])
        below_w = np.where(wt[HIST:] < x)[0]
        cw = int(below_w[0]) + 1 if below_w.size else math.inf
        res["windowed_crossed_by_kstar"].append(cw <= math.ceil(ks) if math.isfinite(ks) else False)

    cross = np.array(res["cross"], float)
    keta = np.array(res["keta"], float)
    finite = np.isfinite(keta)
    return {
        "episodes": len(cross), "rho_bar": rho_bar, "mean_kstar": float(np.mean(res["kstar"])),
        "crossed_by_kstar": float(np.mean(res["crossed_by_kstar"])),
        "median_cross": float(np.median(cross)), "p95_cross": float(np.quantile(cross, 0.95, method="higher")),
        "median_keta": float(np.median(keta[finite])) if finite.any() else math.inf,
        "keta_available": float(finite.mean()),
        "crossed_by_keta": float(np.mean(np.array(res["crossed_by_keta"])[finite])) if finite.any() else float("nan"),
        "windowed_crossed_by_kstar": float(np.mean(res["windowed_crossed_by_kstar"])),
    }


def run() -> dict:
    out = {}
    for i, (p, ds, bank) in enumerate(C.banks()):
        W, _ = C.select_window(bank)
        out[C.label(p, ds)] = {a: simulate(bank, a, W, 800 + i) for a in ATTACKS}
    return out


def _fig(res) -> str:
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.2))
    for a, m in zip(ATTACKS, "os^"):
        v = [r[a] for r in res.values() if r[a]["episodes"]]
        ax[0].scatter([x["mean_kstar"] for x in v], [x["crossed_by_kstar"] for x in v], marker=m, label=a)
        ax[1].scatter([x["median_keta"] for x in v], [x["p95_cross"] for x in v], marker=m, label=a)
    ax[0].axhline(0.95, color="gray", lw=0.7)
    ax[0].set_xlabel("expected-evidence time k*")
    ax[0].set_ylabel("share of runs crossed by k*")
    ax[0].legend(fontsize=7)
    lim = max(ax[1].get_xlim()[1], ax[1].get_ylim()[1])
    ax[1].plot([0, lim], [0, lim], "k--", lw=0.7)
    ax[1].set_xlabel("95% bound time k_0.05")
    ax[1].set_ylabel("95th percentile of actual crossing")
    fig.tight_layout()
    p = C.figure_path(EXP, "crossing.png")
    fig.savefig(p, dpi=130)
    plt.close(fig)
    return p.name


def readme(res, fig) -> str:
    rows = []
    for k, by in res.items():
        for a, r in by.items():
            if not r["episodes"]:
                continue
            rows.append(f"| {k} | {a} | {r['mean_kstar']:.0f} | {r['crossed_by_kstar']:.2f} | {r['median_cross']:.0f} "
                        f"| {r['p95_cross']:.0f} | {r['median_keta']:.0f} | {r['crossed_by_keta']:.3f} "
                        f"| {r['windowed_crossed_by_kstar']:.2f} |")
    share = [r["crossed_by_kstar"] for by in res.values() for r in by.values() if r["episodes"]]
    ok = [r["crossed_by_keta"] for by in res.values() for r in by.values() if r["episodes"] and r["keta_available"] > 0]
    ratio = [r["median_keta"] / r["p95_cross"] for by in res.values() for r in by.values()
             if r["episodes"] and math.isfinite(r["median_keta"])]
    return f"""# R08 - Expected-evidence crossing versus stochastic revocation

## Question
Theorem 6 is about the expected-evidence trajectory. When does the actual trust cross, if the post-compromise mean
need not be constant?

## Results
* The expected-evidence time is not a guarantee: by ceil(k*) the realized trust has crossed in only {min(share):.2f}-{max(share):.2f} of runs
  (median {np.median(share):.2f}).
* The high-probability bound holds: in every setting at least {min(ok):.3f} of runs have crossed by k_0.05
  (target 0.95), including drifting (time-varying) post-compromise means.
* It is conservative: the median k_0.05 is {np.median(ratio):.1f}x the observed 95th-percentile crossing time.
* The controller's windowed signal is serially dependent, so the bound's assumption does not hold for it; its
  column is empirical only.

| Setting | attack | k* | crossed by k* | median crossing | p95 crossing | k_0.05 (median) | crossed by k_0.05 | windowed: crossed by k* |
|---|---|---:|---:|---:|---:|---:|---:|---:|
{chr(10).join(rows)}

![crossing](figures/{fig})

Level x is half way between the trust at compromise and T*(rho_bar); 400 episodes per setting.
Corrected Corollary 1: if E[s_t | past] <= rho_bar after the compromise and x = theta_c / kappa > T*(rho_bar), the
capability is revoked by step k with probability at least 1 - exp(-2 (nu W1 - g^k A)_+^2 / (R^2 W2)).
"""


def main() -> None:
    res = run()
    fig = _fig(res)
    C.write_results(EXP, {"gamma": GAMMA, "omega": OMEGA, "eta": ETA, "history": HIST, "post": POST,
                          "results": res, "figures": [fig]})
    C.write_readme(EXP, readme(res, fig))
    print(readme(res, fig))


if __name__ == "__main__":
    main()
