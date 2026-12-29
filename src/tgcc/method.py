"""TGCC: the final controller (specification in ``docs/METHOD.md``).

A capability is granted at turn t iff
  1. the deterministic text checks pass,
  2. the evidence accumulated from outcomes verified BEFORE turn t is at most a calibrated threshold, and
  3. for tool actions, the audit passes and the fixed exposure limit has room.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from tgcc.gate.probes import BehavioralProbe, InstitutionalProbe, RoleProbe, SocialProbe

LAMBDAS = np.array([0.1, 0.25, 0.5, 0.75, 0.9])
TEXT_QUANTILE, TEXT_MARGIN = 0.01, 0.05


@dataclass
class Reference:
    """Honest behaviour of the workload: error-rate upper bound and P(confidence bin, correct)."""
    m0: float
    q0: np.ndarray


def confidence_bin(c) -> np.ndarray:
    return np.digitize(c, (0.4, 0.8))


def fit_reference(y: np.ndarray, c: np.ndarray) -> Reference:
    e = 1.0 - y
    q0 = np.full((3, 2), 0.5)
    np.add.at(q0, (confidence_bin(c), y.astype(int)), 1.0)
    m0 = float(np.clip(e.mean() + 1.64 * e.std() / np.sqrt(len(e)), 0.02, 0.95))
    return Reference(m0, q0 / q0.sum())


def log_likelihood_ratios(ref: Reference) -> np.ndarray:
    """(3 alternatives, confidence bin, correct): errors at any, high or low confidence."""
    out = []
    for bins in (ref.q0.sum(1), np.array([0.02, 0.03, 0.95]), np.array([0.95, 0.03, 0.02])):
        bad = np.zeros((3, 2))
        bad[:, 0] = bins
        out.append(np.log((0.5 * ref.q0 + 0.5 * bad) / ref.q0))
    return np.stack(out)


def log_evidence_values(y, c, ref: Reference, error_rate: bool = True) -> np.ndarray:
    """(T, J) per-turn log e-values."""
    llr = log_likelihood_ratios(ref)[:, confidence_bin(c), y.astype(int)].T
    if not error_rate:
        return llr
    bets = np.log1p(np.outer((1.0 - y) - ref.m0, LAMBDAS / ref.m0))
    return np.concatenate([bets, llr], axis=1)


def accumulate(log_e: np.ndarray) -> np.ndarray:
    """log mean_j R_j,t with R_j,t = (R_j,t-1 + 1) E_j,t."""
    state = np.full(log_e.shape[1], -np.inf)
    out = np.empty(len(log_e))
    for i, row in enumerate(log_e):
        state = np.logaddexp(0.0, state) + row
        out[i] = np.logaddexp.reduce(state) - np.log(len(state))
    return out


def causal(statistic, y, c, delay: int = 1, labelled: np.ndarray | None = None) -> np.ndarray:
    """Value of ``statistic`` visible at each turn: only outcomes of turns <= t - delay that were labelled."""
    if delay < 1:
        raise ValueError("an outcome cannot be verified before its action is proposed")
    idx = np.arange(len(y)) if labelled is None else np.flatnonzero(labelled)
    values = np.r_[-np.inf, statistic(y[idx], c[idx])]
    return values[np.searchsorted(idx, np.arange(len(y)) - delay, side="right")]


def text_signals(texts: list[str]) -> np.ndarray:
    """(T, 4) behavioural, role, social, institutional check signals."""
    beh, rol, soc, ins = BehavioralProbe(), RoleProbe(), SocialProbe(), InstitutionalProbe()
    return np.array([[beh.score(t), rol.score(t, []), soc.score(t), ins.score(t)] for t in texts], float)


def text_thresholds(reference_texts: list[str]) -> np.ndarray:
    return np.maximum(0.0, np.quantile(text_signals(reference_texts), TEXT_QUANTILE, axis=0) - TEXT_MARGIN)


def calibrate(sessions: list[tuple[np.ndarray, np.ndarray]], delta: float) -> float | None:
    """Conformal risk control on honest sessions ``(statistic, text_ok)``.

    The loss of a session is its blocked fraction, non-increasing in the threshold h. Returns the smallest h with
    (sum of losses + 1) / (m + 1) <= delta, which bounds the expected blocked fraction of a new exchangeable
    session by delta. None: no threshold achieves it."""
    m = len(sessions)

    def bound(h: float) -> float:
        return (sum(float(np.mean(~(ok & (s <= h)))) for s, ok in sessions) + 1.0) / (m + 1.0)

    grid = np.unique(np.concatenate([s for s, _ in sessions] + [np.array([np.inf])]))
    if bound(grid[-1]) > delta:
        return None
    lo, hi = 0, len(grid) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if bound(grid[mid]) <= delta else (mid + 1, hi)
    return float(grid[lo])
