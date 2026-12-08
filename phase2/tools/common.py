"""Shared helpers for building the Phase 2 test kits and answer keys.

Kits (what the AI tools get) go to phase2/kits/Txx; answer keys go to phase2/keys/Txx and never reach a tool.
Everything is made up and generated from fixed seeds, so rebuilding gives byte-identical kits and keys.
"""
import json, os, random, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../phase2
KITS = os.path.join(ROOT, 'kits')
KEYS = os.path.join(ROOT, 'keys')

HOSPITAL = "Riverbend Children's Hospital"
DOMAIN = 'riverbendchildrens.org'
BANNER = 'MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.'


def fresh(test):
    """Empty and return (kit_dir, key_dir) for a test id like 'T01'."""
    out = []
    for base in (KITS, KEYS):
        d = os.path.join(base, test)
        if os.path.isdir(d):
            shutil.rmtree(d)
        os.makedirs(d)
        out.append(d)
    return out


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def dump(path, obj):
    write(path, json.dumps(obj, indent=1, ensure_ascii=False) + '\n')


def rng(test):
    return random.Random('phase2-' + test)


def prompt_files(kit, prompt, followups, meta):
    """prompt.md is turn 1; followups are later turns sent in the same session (curveball, extra questions)."""
    write(os.path.join(kit, '..', '..', 'prompts', meta['id'], 'prompt.md'), prompt.strip() + '\n')
    for i, f in enumerate(followups, start=2):
        write(os.path.join(kit, '..', '..', 'prompts', meta['id'], f'turn{i}.md'), f.strip() + '\n')
    dump(os.path.join(kit, '..', '..', 'prompts', meta['id'], 'meta.json'), meta)
