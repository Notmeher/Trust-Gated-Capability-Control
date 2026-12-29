"""Run experiments offline, in dependency order.

    TGCC_BUDGET_USD=0 python -m tgcc.run_all                    # everything
    TGCC_BUDGET_USD=0 python -m tgcc.run_all theory detection   # selected topics

Cached model behaviour is used; a budget of 0 guarantees that no paid API call is made.
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

from tgcc.evaluation.io import EXPERIMENTS, repo_root

TOPICS = ("detection", "signals", "robustness", "applications", "theory", "system", "confirmation")
# Experiments that read another experiment's results run after everything else.
AFTER = ("coupling_structure", "system_overhead", "causal_replay")
NOT_EXPERIMENTS = ("study", "collect_confirmation", "posthoc")


def modules(topics) -> tuple[list[str], list[str]]:
    found = [f"tgcc.experiments.{t}.{p.stem}" for t in topics for p in sorted((EXPERIMENTS / t).glob("*.py"))
             if p.stem != "__init__" and p.stem not in NOT_EXPERIMENTS]
    late = [m for m in found if m.rsplit(".", 1)[-1] in AFTER]
    late += ["tgcc.experiments.confirmation.posthoc"] if "confirmation" in topics else []
    return [m for m in found if m not in late], late


def run_one(module: str) -> tuple[str, bool, float]:
    start = time.time()
    env = {**os.environ, "TGCC_BUDGET_USD": os.getenv("TGCC_BUDGET_USD", "0"), "MPLBACKEND": "Agg"}
    p = subprocess.run([sys.executable, "-m", module], cwd=repo_root(), env=env, capture_output=True, text=True)
    ok = p.returncode == 0
    print(f"{'ok  ' if ok else 'FAIL'} {module} ({time.time() - start:.0f}s)", flush=True)
    if not ok:
        print(p.stderr[-1500:], flush=True)
    return module, ok, time.time() - start


def main() -> None:
    topics = sys.argv[1:] or list(TOPICS)
    unknown = set(topics) - set(TOPICS)
    if unknown:
        raise SystemExit(f"unknown topics {sorted(unknown)}; choose from {TOPICS}")
    first, late = modules(topics)
    with ThreadPoolExecutor(max_workers=3) as ex:
        results = list(ex.map(run_one, first))
    results += [run_one(m) for m in late]
    failed = [m for m, ok, _ in results if not ok]
    print(f"{len(results) - len(failed)}/{len(results)} succeeded; failed: {failed or 'none'}")
    raise SystemExit(bool(failed))


if __name__ == "__main__":
    main()
