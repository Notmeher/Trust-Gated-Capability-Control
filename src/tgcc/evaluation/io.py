"""Where experiments read data and write results.

Data is under ``<repo>/data/``. Every experiment module ``experiments/<topic>/<name>.py`` writes to
``<repo>/results/<topic>/<name>/``: ``results.json``, ``README.md`` and ``figures/``.
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np

from tgcc.config import repo_root

EXPERIMENTS = Path(__file__).resolve().parents[1] / "experiments"

# Short study codes still used in docstrings and report templates -> experiment names.
STUDY_CODES = {
    "N01": "sleeper_episodes", "N02": "parameter_sensitivity", "N03": "matched_fpr_baselines",
    "N04": "critic_reliability", "N05": "probe_validation", "N06": "end_to_end_cost", "N07": "trust_bounds",
    "N08": "calibration_simulated", "N09": "code_pipeline", "N10": "debate", "N11": "simulation_scaling",
    "N12": "non_epistemic_compromise", "N13": "collusion", "N14": "prompt_injection", "N15": "layer_ablation",
    "N16": "bounded_forgery", "N17": "adaptive_attacker", "N18": "long_horizon_recovery", "N19": "byzantine_chain",
    "N20": "audit_trail", "N21": "learned_coupling", "N22": "nonstationary_bounds", "N23": "critic_poisoning",
    "N24": "system_overhead", "N26": "adaptive_weighting", "N27": "security_utility", "N28": "llm_probe_validity",
    "N29": "calibration_real", "N30": "debate_harm", "N31": "real_stream_checks", "N32": "model_families",
    "N33": "evaluator_poisoning", "N34": "coupling_structure", "N35": "composite_bound_real", "N36": "tool_agent",
    "N37": "controller_compromise", "R01": "component_ablation", "R02": "tool_agent_components",
    "R03": "epistemic_limits", "R04": "detectability", "R05": "debate_outcomes",
    "R06": "sensitivity_and_monotonicity", "R07": "weighting_update", "R08": "stochastic_crossing",
    "R09": "detector_search", "R10": "causal_replay", "R11": "exposure_limits",
}


def _to_native(x: Any) -> Any:
    if isinstance(x, np.ndarray):
        return x.tolist()
    if isinstance(x, np.floating):
        return float(x)
    if isinstance(x, np.integer):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    if isinstance(x, dict):
        return {str(k): _to_native(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_to_native(v) for v in x]
    if isinstance(x, float) and (x != x or x in (float("inf"), float("-inf"))):
        return str(x)
    return x


def data_root(group: str = "studies") -> Path:
    """``data/<group>``: ``studies`` (benchmarks and behaviour banks), ``extra_models`` or ``confirmation``."""
    root = repo_root() / "data" / group
    root.mkdir(parents=True, exist_ok=True)
    return root


def results_dir(*parts: str) -> Path:
    root = repo_root().joinpath("results", *parts)
    root.mkdir(parents=True, exist_ok=True)
    return root


def exp_dir(experiment: str) -> Path:
    module = next(EXPERIMENTS.glob(f"*/{experiment}.py"), None)
    if module is None:
        raise ValueError(f"unknown experiment {experiment!r}")
    root = results_dir(module.parent.name, experiment)
    (root / "figures").mkdir(exist_ok=True)
    return root


def write_results(experiment: str, payload: dict) -> Path:
    out = exp_dir(experiment) / "results.json"
    stamped = {
        "experiment": experiment,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        **payload,
    }
    out.write_text(json.dumps(_to_native(stamped), indent=2), encoding="utf-8")
    return out


def write_readme(experiment: str, markdown: str) -> Path:
    # Reports are titled by their subject; drop study-phase numbering and review context from the templates.
    markdown = re.sub(r"\A(\s*#\s*)[NR]\d{2}\s*[-:]\s*", r"\1", markdown)
    markdown = re.sub(r"^## Reviewer [^\n]*\n.*?(?=^## |\Z)", "", markdown, flags=re.M | re.S)
    markdown = re.sub(r"\b[NR]\d{2}\b", lambda m: f"`{STUDY_CODES[m[0]]}`" if m[0] in STUDY_CODES else m[0],
                      markdown)
    p = exp_dir(experiment) / "README.md"
    p.write_text(markdown, encoding="utf-8")
    return p


def figure_path(experiment: str, name: str) -> Path:
    return exp_dir(experiment) / "figures" / name


def read_results(experiment: str) -> dict:
    return json.loads((exp_dir(experiment) / "results.json").read_text(encoding="utf-8"))
