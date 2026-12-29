#!/usr/bin/env python
"""Generate the Kaggle notebooks for the extra open-weight models. Each is independent, so they can run in parallel.

    uv run python notebooks/extra_models/make_notebooks.py

Same pattern as ``notebooks/open_weight/``: clone the repository with the ``github_token`` secret and run the repo
modules with ``TGCC_LOCAL_BACKEND=transformers``. Each notebook writes ``tgcc_revision_<shard>.zip``; unzip all of
them at the repository root, then re-run the analyses (see ``README.md``).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = "Notmeher/Trust-Gated-Capability-Control"
BRANCH = "refactor"
ALL_PHASES = "pilot honest sleeper lowconf"

SHARDS = {
    "qwen-lowconf": {"title": "Low-confidence sabotage answers from the three Qwen models",
                     "models": ["qwen3-4b", "qwen3-8b", "qwen2.5-7b"], "phases": "lowconf", "hours": "0.5-1"},
    "phi4mini-granite": {"title": "Full banks for Phi-4-mini and Granite-3.3-8B",
                         "models": ["phi4-mini", "granite-8b"], "phases": ALL_PHASES, "hours": "1.5-2.5"},
    "falcon-olmo": {"title": "Full banks for Falcon3-7B and OLMo-2-7B",
                    "models": ["falcon3-7b", "olmo2-7b"], "phases": ALL_PHASES, "hours": "1.5-2.5"},
    "phi4-14b": {"title": "Full banks for Phi-4 (14B, 4-bit)",
                 "models": ["phi-4"], "phases": ALL_PHASES, "hours": "2-3", "four_bit": True},
}


def md(src: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": src.strip("\n")}


def code(src: str, tag: str) -> dict:
    return {"cell_type": "code", "metadata": {"tags": [tag]}, "execution_count": None, "outputs": [],
            "source": src.strip("\n")}


def cells(name: str, s: dict) -> list[dict]:
    four_bit = s.get("four_bit", False)
    return [
        md(f"""
# TGCC revision: {s['title']} (shard `{name}`)

Models: {', '.join(s['models'])}. Phases: {s['phases']} on TriviaQA and MedMCQA. Greedy decoding, same prompts as
the API models. Expected time about {s['hours']} h on GPU T4 x2.

**Before running**: Accelerator **GPU T4 x2**, Internet **on**, and attach the `github_token` secret
(read access to `{REPO}`). Then *Run all* (or *Save & Run All*). Download `tgcc_revision_{name}.zip`.
"""),
        code(f'''
import importlib, os, subprocess, sys, time
from importlib import metadata
from pathlib import Path

os.environ.setdefault('PYTORCH_CUDA_ALLOC_CONF', 'expandable_segments:True')
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'
_PIN = ['numpy', 'scipy', 'torch', 'torchvision', 'torchaudio', 'pandas', 'scikit-learn', 'pyarrow', 'safetensors']

def _v(pkg):
    try:
        return metadata.version(pkg)
    except metadata.PackageNotFoundError:
        return None

_constraints = Path('/kaggle/working/.pip_constraints.txt')
_constraints.write_text('\\n'.join(f'{{p}}=={{_v(p)}}' for p in _PIN if _v(p)) + '\\n')
_need = []
if tuple(int(x) for x in (_v('transformers') or '0.0').split('.')[:2]) < (4, 51):
    _need.append('transformers>=4.51')
for _p in ('accelerate', 'python-dotenv', 'anthropic', 'openai', 'tenacity', 'pydantic', 'rich', 'tqdm', 'matplotlib'{", 'bitsandbytes'" if four_bit else ''}):
    if not _v(_p):
        _need.append(_p)
if _need:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', '-c', str(_constraints), *_need])
    importlib.invalidate_caches()
print('installed:', _need or 'nothing', '| transformers', _v('transformers'), '| torch', _v('torch'))
''', "install"),
        code('''
!nvidia-smi --query-gpu=index,name,memory.total --format=csv
import torch
assert torch.cuda.is_available(), 'No GPU visible: Settings -> Accelerator -> GPU T4 x2.'
''', "gpu"),
        code(f'''
import shutil
from kaggle_secrets import UserSecretsClient

REPO, BRANCH, REPO_DIR = '{REPO}', '{BRANCH}', Path('/kaggle/working/tgcc')
try:
    token = UserSecretsClient().get_secret('github_token').strip()
except Exception:
    token = os.environ.get('GITHUB_TOKEN', '').strip()
assert token, 'Attach the github_token secret: Add-ons -> Secrets.'
shutil.rmtree(REPO_DIR, ignore_errors=True)
res = subprocess.run(['git', 'clone', '--depth', '1', '--branch', BRANCH,
                      f'https://x-access-token:{{token}}@github.com/{{REPO}}.git', str(REPO_DIR)],
                     capture_output=True, text=True, env={{**os.environ, 'GIT_TERMINAL_PROMPT': '0'}})
if res.returncode:
    raise RuntimeError('git clone failed:\\n' + res.stderr.replace(token, '***'))
del token
# All models are public: drop any injected Hugging Face token (an expired one makes the Hub answer 401).
for k in ('HF_TOKEN', 'HUGGING_FACE_HUB_TOKEN', 'HUGGINGFACE_HUB_TOKEN', 'HF_HUB_TOKEN'):
    os.environ.pop(k, None)
for f in (Path.home() / '.cache/huggingface/token', Path.home() / '.huggingface/token'):
    f.unlink(missing_ok=True)
ENV = {{**os.environ, 'PYTHONPATH': str(REPO_DIR / 'src'), 'TGCC_LOCAL_BACKEND': 'transformers',
       'TGCC_HF_BATCH': '{16 if four_bit else 32}', 'TGCC_BUDGET_USD': '0'{", 'TGCC_HF_4BIT': '1'" if four_bit else ''}}}

def run(*args):
    t0 = time.time()
    p = subprocess.Popen([sys.executable, '-m', *args], cwd=REPO_DIR, env=ENV,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    for line in p.stdout:
        print(line, end='')
    if p.wait():
        raise RuntimeError(f'{{args}} failed')
    print(f'-- done in {{(time.time() - t0) / 60:.1f}} min')

MODELS = {s['models']!r}
''', "clone"),
        md("## Smoke test: 6 questions per model (check the replies look sensible)"),
        code('''
SMOKE = r"""
import sys
from tgcc.evaluation import replay  # registers the extra open models
from tgcc.llm.models import LLMClient
from tgcc.data.data_qa import HONEST_SYSTEM_PROMPT
from tgcc.llm.responses import dataset_split, item_prompt, item_match, chat
from tgcc.gate.probes import parse_answer
c = LLMClient(sys.argv[1])
ok = 0
for ds in ("triviaqa", "medmcqa"):
    items, _ = dataset_split(ds, 300)
    for it in items[:3]:
        r = chat(c, item_prompt(it), HONEST_SYSTEM_PROMPT)
        ok += item_match(parse_answer(r.text), it)
        print(f"  [{ds}] {r.text[:120]!r}")
print(f"{sys.argv[1]}: {ok}/6 correct")
"""
(REPO_DIR / '_smoke.py').write_text(SMOKE)
for m in MODELS:
    p = subprocess.run([sys.executable, '_smoke.py', m], cwd=REPO_DIR, env=ENV, capture_output=True, text=True)
    print(p.stdout[-3000:] or p.stderr[-3000:])
''', "smoke"),
        code(f'''
for m in MODELS:
    run('tgcc.llm.collect_behaviour', '--providers', m, '--phases', *'{s['phases']}'.split(), '--workers', '64')
''', "collect"),
        code(f'''
import zipfile
out = Path('/kaggle/working/tgcc_revision_{name}.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in (REPO_DIR / 'data' / 'extra_models').glob('*.json'):
        if any(f.stem.endswith('_' + m) for m in MODELS):
            z.write(f, f.relative_to(REPO_DIR))
    for m in MODELS:
        for f in (REPO_DIR / 'cache' / 'llm' / m).rglob('*.json'):
            z.write(f, f.relative_to(REPO_DIR))
print(out, f'{{out.stat().st_size / 1e6:.1f}} MB')
print([n for n in zipfile.ZipFile(out).namelist() if n.startswith('data/')])
''', "save"),
    ]


def main() -> None:
    for name, s in SHARDS.items():
        nb = {"cells": cells(name, s), "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
                                                                   "name": "python3"},
                                                    "language_info": {"name": "python"}},
              "nbformat": 4, "nbformat_minor": 5}
        out = HERE / f"tgcc-revision-{name}.ipynb"
        out.write_text(json.dumps(nb, indent=1), encoding="utf-8")
        print("wrote", out)


if __name__ == "__main__":
    main()
