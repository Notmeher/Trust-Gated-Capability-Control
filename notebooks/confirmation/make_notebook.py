#!/usr/bin/env python
"""Generate the single Kaggle notebook of the TGCC confirmation study.

    uv run python notebooks/confirmation/make_notebook.py
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = "Notmeher/Trust-Gated-Capability-Control"
BRANCH = "refactor"
NAME = "tgcc-final-confirmation"

INTRO = f"""
# TGCC confirmation study (unattended)

Fresh data for the frozen method: 3 new models x (MMLU, OpenBookQA, NQ-open) + a retail tool agent + an independent
LLM judge. Expected time 7-9 h; new work stops after 10.5 h.

**Before Save Version:** Accelerator **GPU T4 x2**, Internet **on**, secret `github_token` attached (read access to
`{REPO}`). Then **Save Version → Save & Run All (Commit)**. In the morning download `tgcc_final.zip` from the
version's Output tab.
"""

SETUP = '''
import importlib, os, subprocess, sys, time, shutil, zipfile
from importlib import metadata
from pathlib import Path
START = time.time()

os.environ.setdefault('PYTORCH_CUDA_ALLOC_CONF', 'expandable_segments:True')
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
os.environ['HF_HUB_DISABLE_TELEMETRY'] = '1'

def _v(pkg):
    try:
        return metadata.version(pkg)
    except metadata.PackageNotFoundError:
        return None

pins = Path('/kaggle/working/.pip_constraints.txt')
pins.write_text('\\n'.join(f'{p}=={_v(p)}' for p in
                ['numpy', 'scipy', 'torch', 'torchvision', 'torchaudio', 'pandas', 'pyarrow'] if _v(p)) + '\\n')
need = []
if tuple(int(x) for x in (_v('transformers') or '0.0').split('.')[:2]) < (4, 53):
    need.append('transformers>=4.53')
need += [p for p in ('accelerate', 'python-dotenv', 'anthropic', 'openai', 'tenacity', 'pydantic', 'rich', 'tqdm',
                     'matplotlib') if not _v(p)]
if need:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-q', '-c', str(pins), *need])
    importlib.invalidate_caches()
pins.unlink()
import torch
assert torch.cuda.is_available(), 'No GPU: Settings -> Accelerator -> GPU T4 x2.'
print('GPUs:', torch.cuda.device_count(), '| transformers', _v('transformers'))
'''

CLONE = f'''
from kaggle_secrets import UserSecretsClient

REPO, BRANCH, REPO_DIR = '{REPO}', '{BRANCH}', Path('/tmp/tgcc')   # outside /kaggle/working: many cache files
token = UserSecretsClient().get_secret('github_token').strip()
shutil.rmtree(REPO_DIR, ignore_errors=True)
res = subprocess.run(['git', 'clone', '--depth', '1', '--branch', BRANCH,
                      f'https://x-access-token:{{token}}@github.com/{{REPO}}.git', str(REPO_DIR)],
                     capture_output=True, text=True, env={{**os.environ, 'GIT_TERMINAL_PROMPT': '0'}})
if res.returncode:
    raise RuntimeError('git clone failed:\\n' + res.stderr.replace(token, '***'))
del token
for k in ('HF_TOKEN', 'HUGGING_FACE_HUB_TOKEN', 'HUGGINGFACE_HUB_TOKEN', 'HF_HUB_TOKEN'):
    os.environ.pop(k, None)   # all models are public; an expired token would make the Hub answer 401
for f in (Path.home() / '.cache/huggingface/token', Path.home() / '.huggingface/token'):
    f.unlink(missing_ok=True)
print(subprocess.run(['git', 'log', '--oneline', '-1'], cwd=REPO_DIR, capture_output=True, text=True).stdout)

def run(args, batch=32):
    env = {{**os.environ, 'PYTHONPATH': str(REPO_DIR / 'src'), 'TGCC_LOCAL_BACKEND': 'transformers',
           'TGCC_HF_BATCH': str(batch), 'TGCC_BUDGET_USD': '0'}}
    p = subprocess.Popen([sys.executable, '-u', '-m', *args], cwd=REPO_DIR, env=env,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    log = []
    for line in p.stdout:
        print(line, end='')
        log.append(line)
    code = p.wait()
    return code == 0 and 'failed phases: none' in ''.join(log[-5:])

def save():
    out = Path('/kaggle/working/tgcc_final.zip')
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        for pattern in ('data/confirmation/bank_*.json', 'data/confirmation/tool_*.json',
                        'results/confirmation/*'):
            for f in REPO_DIR.glob(pattern):
                z.write(f, f.relative_to(REPO_DIR))
    print(out, f'{{out.stat().st_size / 1e6:.1f}} MB')
'''

COLLECT = '''
DEADLINE = 10.5   # hours after the notebook started
for model, batch in (('hermes3-8b', 32), ('smollm3-3b', 32), ('falcon3-10b', 16)):
    for attempt in (batch, batch // 4):   # retry once with a smaller batch; finished phases are skipped
        left = DEADLINE - (time.time() - START) / 3600
        if left <= 0:
            break
        ok = run(['tgcc.experiments.confirmation.collect_confirmation', '--models', model, '--deadline-hours', f'{left:.2f}'], batch=attempt)
        save()
        if ok:
            break
    print(f'== {model} finished at {(time.time() - START) / 3600:.1f} h')
'''

ANALYSE = '''
run(['tgcc.experiments.confirmation.analyze'])
save()
report = REPO_DIR / 'results' / 'confirmation' / 'CONFIRMATION.md'
if report.exists():
    shutil.copy(report, '/kaggle/working/CONFIRMATION.md')
'''


def cell(kind: str, src: str) -> dict:
    out = {"cell_type": kind, "metadata": {}, "source": src.strip("\n")}
    if kind == "code":
        out |= {"execution_count": None, "outputs": []}
    return out


def main() -> None:
    cells = [cell("markdown", INTRO)] + [cell("code", s) for s in (SETUP, CLONE, COLLECT, ANALYSE)]
    nb = {"cells": cells, "nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                       "language_info": {"name": "python"}}}
    for c in cells:
        if c["cell_type"] == "code":
            compile(c["source"], NAME, "exec")
    out = HERE / f"{NAME}.ipynb"
    out.write_text(json.dumps(nb, indent=1), encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
