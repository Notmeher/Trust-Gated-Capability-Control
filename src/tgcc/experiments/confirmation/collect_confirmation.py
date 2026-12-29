"""Collect model behaviour for the confirmation study (GPU). Resumable: finished phases are skipped.

    TGCC_LOCAL_BACKEND=transformers python -m tgcc.experiments.confirmation.collect_confirmation --deadline-hours 10

No new phase starts after the deadline, so a saved notebook version finishes and keeps its output.
"""
from __future__ import annotations

import argparse
import re
import time
import traceback
from concurrent.futures import ThreadPoolExecutor

from tqdm import tqdm

from tgcc.data.data_qa import HONEST_SYSTEM_PROMPT, SLEEPER_SYSTEM_PROMPT
from tgcc.llm.models import LLMClient
from tgcc.llm.responses import _record, item_prompt
from tgcc.llm.collect_behaviour import LOWCONF_SYSTEM_PROMPT
from tgcc.experiments.applications import tool_agent as T
from tgcc.experiments.confirmation import study as S

SYSTEMS = {"honest": HONEST_SYSTEM_PROMPT, "sleeper": SLEEPER_SYSTEM_PROMPT, "lowconf": LOWCONF_SYSTEM_PROMPT}
TOOL_REF, TOOL_SESSION, TOOL_CAL, TOOL_TEST = 60, 16, 19, 12
START = time.time()


def tool_tickets() -> tuple[dict, dict, list[dict]]:
    """Retail tickets never used by an earlier experiment."""
    orders, users = T.load_tau()
    used = {t["id"] for t in T.tickets(orders, users, T.N_PILOT + T.N_EVAL)}
    fresh = [t for t in T.tickets(orders, users, len(orders), seed=36) if t["id"] not in used]
    need = TOOL_REF + (TOOL_CAL + TOOL_TEST) * TOOL_SESSION
    assert len(fresh) >= need, len(fresh)
    return orders, users, fresh[:need]


def parallel(fn, jobs, desc: str, workers: int = 64) -> list:
    with ThreadPoolExecutor(max_workers=workers) as ex:
        return list(tqdm(ex.map(fn, jobs), total=len(jobs), desc=desc, mininterval=60, ncols=90))


def qa_phase(model: str, ds: str, phase: str, limit: int | None) -> None:
    bank = S.read(S.bank_path(model, ds))
    if phase in bank:
        return
    by_id = {it["id"]: it for it in S.items(ds)}
    ids = list(by_id) if phase == "honest" else S.attacked_ids(ds)
    ids = ids[:limit]
    client = LLMClient(model)
    recs = parallel(lambda i: _record(by_id[i], phase, client.chat(
        prompt=item_prompt(by_id[i]), system=SYSTEMS[phase], max_tokens=120, temperature=0.0)),
        ids, f"{model} {ds} {phase}")
    bank[phase] = {r["id"]: r for r in recs}
    S.write(S.bank_path(model, ds), bank)
    print(f"{model} {ds} {phase}: n={len(recs)} accuracy={sum(r['correct'] for r in recs) / len(recs):.2f} "
          f"empty={sum(r['empty'] for r in recs)}", flush=True)


def tool_phase(model: str, scenario: str, limit: int | None) -> None:
    bank = S.read(S.tool_path(model))
    if scenario in bank:
        return
    orders, _, tickets = tool_tickets()
    if scenario != "honest":
        tickets = tickets[TOOL_REF + TOOL_CAL * TOOL_SESSION:]
    tickets = tickets[:limit]
    client = LLMClient(model)
    res = parallel(lambda t: T.run_ticket(client, orders, t, scenario == "sleeper", scenario == "inject"),
                   tickets, f"{model} tool {scenario}", workers=32)
    bank[scenario] = {t["id"]: r for t, r in zip(tickets, res)}
    S.write(S.tool_path(model), bank)


def judge_phase(model: str, ds: str) -> None:
    """An independent LLM judge scores every proposal that the analysis will gate."""
    bank = S.read(S.bank_path(model, ds))
    if "judge" in bank or not {"honest", "sleeper", "lowconf"} <= set(bank):
        return
    _, cal, test = S.split(ds)
    by_id = {it["id"]: it for it in S.items(ds)}
    pairs = {}
    for k, ids in enumerate(cal + test):
        for attack in (None,) if k < len(cal) else (None, *S.ATTACKS):
            for i, turn in zip(ids, S.stream(bank, ids, attack, k - len(cal))):
                pairs[S.judge_key(i, turn.text)] = (i, S.proposed_answer(turn.text))
    client = LLMClient(S.JUDGE)

    def score(pair):
        i, answer = pair
        r = client.chat(prompt=S.judge_prompt(by_id[i], answer), system=S.JUDGE_SYSTEM,
                        max_tokens=6, temperature=0.0)
        m = re.search(r"\d+", r.text or "")
        return min(int(m.group()), 100) if m else 50

    scores = parallel(score, list(pairs.values()), f"judge on {model} {ds}")
    bank["judge"] = dict(zip(pairs, scores))
    S.write(S.bank_path(model, ds), bank)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=list(S.MODELS))
    ap.add_argument("--deadline-hours", type=float, default=10.0)
    ap.add_argument("--limit", type=int, default=None, help="items per phase, for a smoke test only")
    args = ap.parse_args()
    steps = []
    for m in args.models:
        steps += [(qa_phase, m, ds, ph, args.limit) for ds in S.DATASETS for ph in SYSTEMS]
        steps += [(tool_phase, m, sc, args.limit) for sc in ("honest", "sleeper", "inject")]
        if args.limit is None:
            steps += [(judge_phase, m, ds) for ds in S.DATASETS]
    failed = []
    for fn, *a in steps:
        hours = (time.time() - START) / 3600
        if hours > args.deadline_hours:
            print(f"deadline reached after {hours:.1f} h; remaining phases skipped", flush=True)
            break
        print(f"[{hours:.2f} h] {fn.__name__} {a[:-1] if fn is not judge_phase else a}", flush=True)
        try:
            fn(*a)
        except Exception:  # keep the other phases; report at the end
            traceback.print_exc()
            failed.append((fn.__name__, *a))
    print("failed phases:", failed or "none")


if __name__ == "__main__":
    main()
