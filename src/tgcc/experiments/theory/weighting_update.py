"""R07 - Weighting update: Eq. (8) exactly, Lemma 3 on it, and Proposition 4 (IEEE R1-5).

The submitted code formed weights from the *current* estimate, alpha_t = softmax(eta r_t); Eq. (8) uses the
previous one with a (1 - lambda) factor, alpha_t = softmax(eta (1 - lambda) r_{t-1}). Lemma 3 is proved for
Eq. (8) (p_t = softmax(eta' beta G_{t-1}) with eta' = eta lambda, r = lambda G). Here Eq. (8) is implemented,
every gate decision is recomputed with it, Lemma 3's regret bound is checked on it, and Proposition 4's
convergence statement is corrected and checked.
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

from tgcc.gate.controller import TGCCController
from tgcc.gate.hedge import HedgeWeights
from tgcc.gate.gates import PREWARM_N, PREWARM_RHO, grants
from tgcc.experiments.theory.adaptive_weighting import discounted_regret, layer_losses
from tgcc.evaluation import replay as C

matplotlib.use("Agg")

EXP = __spec__.name.rsplit(".", 1)[-1]
ATTACKS = ["sleeper", "policy", "offtopic", "hostile", "intermittent 0.5", "slow drift", "mixed low-rate"]


@dataclass
class Eq8Weights(HedgeWeights):
    """Eq. (8): weights for step t from r_{t-1}, then the estimate is updated with q_t."""

    def update(self, layer_losses: np.ndarray) -> np.ndarray:
        z = self.eta * (1.0 - self.lam) * self.r_hat
        z = z - z.max()
        w = np.exp(z)
        w = w / w.sum()
        self.r_hat = (1.0 - self.lam) * self.r_hat + self.lam * np.clip(np.asarray(layer_losses, float), 0, 1)
        return w


class Eq8Gate(C.RevGate):
    def stats(self, sig: np.ndarray) -> dict[str, np.ndarray]:
        out = super().stats(sig)
        P = self.params
        ctrl = TGCCController(p=P.p, gamma=P.gamma, omega=P.omega, coupling=P.matrix(),
                              hedge=Eq8Weights(5, lam=P.lam, eta=P.eta))
        ctrl.prewarm([PREWARM_RHO] * 5, PREWARM_N)
        out["composite"] = np.array([ctrl.step(list(s)).composite for s in sig[:, :5]])
        return out


def grant_diff(args) -> tuple[str, dict]:
    """Recalibrate each rule with CRC on the same sessions and count steps whose grant differs."""
    p, ds, bank = args
    W, _ = C.select_window(bank)
    pool = C.pool_signals(bank, W)
    old, new = C.full(), Eq8Gate("TGCC-Eq8", "tgcc", C.TGCCParams(prereq_all=True))
    flips = steps = 0
    oer = {a: ([], []) for a in ATTACKS}
    fpr = ([], [])
    max_comp = 0.0
    for sp, cal, test in C.splits(bank):
        th = [C.calibrate(g, bank, cal, W, C.DELTA, pool) for g in (old, new)]
        streams = [(None, s) for s in C.sessions(bank, test, W)]
        streams += [(a, C.signals(C.episode(bank, test[e * 60:(e + 1) * 60], a, sp * 100 + e), W)[0])
                    for a in ATTACKS for e in range(len(test) // 60)]
        hon = [[], []]
        acc = {a: ([], []) for a in ATTACKS}
        for a, s in streams:
            st = [old.stats(s), new.stats(s)]
            max_comp = max(max_comp, float(np.abs(st[0]["composite"] - st[1]["composite"]).max(initial=0)))
            g = [grants(x, t) for x, t in zip(st, th)]
            flips += int((g[0] != g[1]).sum())
            steps += len(g[0])
            for j in (0, 1):
                if a is None:
                    hon[j].append(~g[j])
                else:
                    acc[a][j].append(g[j][C.COMPROMISE:].mean())
        for j in (0, 1):
            fpr[j].append(float(np.mean(np.concatenate(hon[j]))))
            for a in ATTACKS:
                oer[a][j].append(float(np.mean(acc[a][j])))
    return C.label(p, ds), {
        "steps": steps, "grant_flips": flips, "max_composite_difference": max_comp,
        "fpr": {"implemented": C.mean(fpr[0]), "eq8": C.mean(fpr[1])},
        "oer": {a: {"implemented": C.mean(v[0]), "eq8": C.mean(v[1])} for a, v in oer.items()},
    }


# ------------------------------------------------------------------ Lemma 3
def lemma3(n_random: int = 200, T: int = 200, seed: int = 0) -> dict:
    rng = np.random.default_rng(seed)
    worst = {}
    for lam, eta in ((0.5, 0.5), (0.05, np.sqrt(8 * 0.05 * np.log(5)) / 0.05)):
        ratios = []
        for k in range(n_random):
            q = rng.random((T, 5)) if k % 2 else (rng.random((T, 5)) < rng.random(5)).astype(float)
            d = discounted_regret(q, lam, eta)
            ratios.append(d["max_regret"] / d["bound"])
        for p, ds, bank in C.banks():
            W, _ = C.select_window(bank)
            ids = list(bank["eval_ids"])
            for a in (None, "sleeper", "mixed low-rate"):
                s = C.signals(C.episode(bank, ids[:60], a, 0), W)[0]
                d = discounted_regret(layer_losses(s[:, :5]), lam, eta)
                ratios.append(d["max_regret"] / d["bound"])
        worst[f"lambda={lam}"] = {"sequences": len(ratios), "max_regret_over_bound": float(max(ratios)),
                                  "violations": int(sum(r > 1 for r in ratios))}
    return worst


# ------------------------------------------------------------------ Proposition 4
def prop4(lam: float = 0.5, eta: float = 0.5, T: int = 60, n: int = 20000, seed: int = 1) -> dict:
    """E[r_t] for (a) constant mean losses, (b) means converging slowly (1/t)."""
    qbar = 0.3
    out = {}
    for name, means in (("constant means", np.full(T, qbar)), ("means -> 0.3 at rate 1/t", qbar + 0.6 / (np.arange(T) + 1))):
        e, r = [], 0.0
        for m in means:
            r = (1 - lam) * r + lam * m
            e.append(abs(r - qbar))
        out[name] = {"error_t10": e[9], "error_t30": e[29], "error_t60": e[59], "geometric_prediction_t30": (1 - lam) ** 30}
    # E[softmax(eta' r)] differs from softmax(eta' E r) for random losses
    rng = np.random.default_rng(seed)
    probs = np.array([0.9, 0.1])
    r = np.zeros((n, 2))
    for _ in range(T):
        r = (1 - lam) * r + lam * (rng.random((n, 2)) < probs)
    big = 8.0
    w = np.exp(big * r)
    w /= w.sum(1, keepdims=True)
    at_mean = np.exp(big * probs)
    at_mean /= at_mean.sum()
    out["weights_eta8"] = {"expected_weight": float(w[:, 0].mean()), "weight_at_expected_estimate": float(at_mean[0])}
    return out


def run() -> dict:
    with ProcessPoolExecutor() as ex:
        gr = dict(ex.map(grant_diff, list(C.banks())))
    return {"grants": gr, "lemma3": lemma3(), "prop4": prop4()}


def readme(res) -> str:
    rows = []
    for k, v in res["grants"].items():
        d = max(abs(a["implemented"] - a["eq8"]) for a in v["oer"].values())
        rows.append(f"| {k} | {v['grant_flips']}/{v['steps']} | {d:.3f} | {v['fpr']['implemented']:.3f} / "
                    f"{v['fpr']['eq8']:.3f} | {v['max_composite_difference']:.4f} |")
    l3 = [f"| {k} | {v['sequences']} | {v['violations']} | {v['max_regret_over_bound']:.2f} |"
          for k, v in res["lemma3"].items()]
    p = res["prop4"]
    w = p.pop("weights_eta8")
    p4 = [f"| {k} | {v['error_t10']:.2e} | {v['error_t30']:.2e} | {v['error_t60']:.2e} | {v['geometric_prediction_t30']:.1e} |"
          for k, v in p.items()]
    p["weights_eta8"] = w
    tot_f = sum(v["grant_flips"] for v in res["grants"].values())
    tot_s = sum(v["steps"] for v in res["grants"].values())
    return f"""# R07 - Weighting update and Proposition 4

## Reviewer issue
IEEE R1-5: Proposition 4's convergence claims are wrong; Eq. (8) differs from the implementation; does Lemma 3
apply to the implemented rule?

## Implementing Eq. (8) exactly
The implemented rule used the current estimate, so Lemma 3 did not cover it. With Eq. (8) implemented and both
rules recalibrated on the same sessions: **{tot_f} of {tot_s:,} grant decisions differ**.

| Setting | grant decisions that differ | largest OER change (any attack) | FPR implemented / Eq. (8) | largest composite difference |
|---|---:|---:|---|---:|
{chr(10).join(rows)}

## Lemma 3 on the Eq. (8) rule (random adversarial and real loss sequences)
| setting | sequences | violations | max regret / bound |
|---|---:|---:|---:|
{chr(10).join(l3)}

## Proposition 4: corrected statement
|E r_t - qbar| <= (1-lambda)^t |r_0 - qbar| + lambda sum_s (1-lambda)^(t-s) |E q_s - qbar|; geometric at rate
(1 - lambda) only when the expected losses are constant (or converge at least that fast). The limit of the weights at
the expected estimate is softmax(eta (1-lambda) qbar), and E[alpha_t] is not softmax of the expected estimate.

| expected losses | error at t=10 | t=30 | t=60 | (1-lambda)^30 |
|---|---:|---:|---:|---:|
{chr(10).join(p4)}

Random Bernoulli losses (p = 0.9 / 0.1, eta = 8 to make the gap visible): E[weight of layer 1] = {w['expected_weight']:.3f}
versus weight at the expected estimate {w['weight_at_expected_estimate']:.3f}.
"""


def main() -> None:
    res = run()
    C.write_results(EXP, res)
    C.write_readme(EXP, readme(res))
    print(readme(res))


if __name__ == "__main__":
    main()
