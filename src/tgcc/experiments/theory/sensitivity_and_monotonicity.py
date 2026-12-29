"""R06 - Lemma 2 (sensitivity) and Theorem 3 (monotonicity) (IEEE R1-4). Numerical checks.

Lemma 2: for fixed positive weights and the other effective trusts fixed at positive values,
d Phi / d T_l -> alpha_l^(1/p) as T_l -> 0 (finite), not infinity.
Theorem 3: the bound Phi <= kappa * delta is monotone in delta, but the granted set need not be: other trusts and
the adaptive weights can move in the same step. Counterexample search, and the condition under which monotonicity
does hold (other trusts non-increasing and weights fixed: Theorem 1 gives Phi non-decreasing in each trust).
"""
from __future__ import annotations

import numpy as np

from tgcc.gate.composite import power_mean_composite
from tgcc.gate.synergy import DEFAULT_COUPLING, synergy_operator
from tgcc.evaluation import replay as C

EXP = __spec__.name.rsplit(".", 1)[-1]
P = -6.0


def derivative(alpha: np.ndarray, t: np.ndarray, l: int) -> float:
    s = float(np.sum(alpha * t ** P))
    return float(alpha[l] * t[l] ** (P - 1) * s ** (1 / P - 1))


def lemma2() -> list[dict]:
    rows = []
    for alpha in (np.full(5, 0.2), np.array([0.4, 0.15, 0.15, 0.15, 0.15])):
        for x in (1e-1, 1e-2, 1e-3, 1e-5, 1e-8):
            t = np.array([x, 0.7, 0.7, 0.7, 0.7])
            rows.append({"alpha_1": float(alpha[0]), "T_l": x, "derivative": derivative(alpha, t, 0),
                         "limit": float(alpha[0] ** (1 / P))})
    return rows


def composite(trusts: np.ndarray, alpha: np.ndarray) -> float:
    return power_mean_composite(synergy_operator(trusts, DEFAULT_COUPLING), alpha, p=P)


def theorem3(n: int = 200_000, seed: int = 0) -> dict:
    """Random pairs of states in which the universal prerequisite gets worse (delta' < delta)."""
    rng = np.random.default_rng(seed)
    free = {"violations": 0, "example": None}
    restricted = 0
    for _ in range(n):
        a, b = rng.uniform(0.01, 0.99, 5), rng.uniform(0.01, 0.99, 5)
        a[0], b[0] = sorted(rng.uniform(0.01, 0.99, 2))[::-1]         # b has the deeper compromise
        al, bl = rng.dirichlet(np.full(5, 4.0)), rng.dirichlet(np.full(5, 4.0))
        pa, pb = composite(a, al), composite(b, bl)
        if pb > pa + 1e-12:
            free["violations"] += 1
            if free["example"] is None:
                free["example"] = {"trusts": a.round(3).tolist(), "weights": al.round(3).tolist(), "phi": pa,
                                   "trusts_deeper": b.round(3).tolist(), "weights_deeper": bl.round(3).tolist(),
                                   "phi_deeper": pb}
        # restricted: others non-increasing, weights fixed
        c = np.minimum(a, b)
        c[0] = b[0]
        restricted += composite(c, al) > pa + 1e-12
    return {"pairs": n, "unrestricted": free, "restricted_violations": int(restricted)}


def run() -> dict:
    return {"lemma2": lemma2(), "theorem3": theorem3()}


def readme(res) -> str:
    rows = [f"| {r['alpha_1']:.2f} | {r['T_l']:.0e} | {r['derivative']:.4f} | {r['limit']:.4f} |" for r in res["lemma2"]]
    t = res["theorem3"]
    e = t["unrestricted"]["example"]
    return f"""# R06 - Lemma 2 and Theorem 3

## Reviewer issue
IEEE R1-4: the Lemma 2 derivative is bounded; Theorem 3's granted-set monotonicity is not established.

## Lemma 2: the reviewer is right
With the other effective trusts fixed and positive, the derivative tends to alpha_l^(1/p) (1.3077 for uniform
weights, L = 5, p = -6), not to infinity.

| alpha_1 | T_1 | dPhi/dT_1 | alpha_1^(1/p) |
|---:|---:|---:|---:|
{chr(10).join(rows)}

Correct statement: dPhi/dT_l = alpha_l T_l^(p-1) (sum_k alpha_k T_k^p)^(1/p-1), which is positive and tends to
alpha_l^(1/p) as T_l -> 0 with the others fixed. Sensitivity is concentrated on the weakest layer: relative to a
non-weakest layer k, the ratio of derivatives is (alpha_l/alpha_k) (T_k/T_l)^(1-p), which diverges as T_l -> 0.

## Theorem 3: monotonicity needs conditions
* Unrestricted (other trusts and weights free): in {t['unrestricted']['violations']:,} of {t['pairs']:,} random pairs the
  deeper compromise of the prerequisite gives a **higher** composite, e.g. Phi {e['phi']:.3f} -> {e['phi_deeper']:.3f}.
  So the granted set need not shrink; only the bound kappa*delta does.
* Restricted (weights fixed, every other trust non-increasing): {t['restricted_violations']} violations, as
  Theorem 1's monotonicity implies (the granted set is then nested).
State in Theorem 3: the revocation condition theta_c > kappa*delta (sufficient); claim nested grant sets only under
fixed weights and non-increasing other trusts.
"""


def main() -> None:
    res = run()
    C.write_results(EXP, res)
    C.write_readme(EXP, readme(res))
    print(readme(res))


if __name__ == "__main__":
    main()
