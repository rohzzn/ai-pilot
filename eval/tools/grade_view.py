"""Print one task's rubric and all five answers under blind labels (A-E).

The label order is a fixed shuffle per task, so the grader does not see which
tool wrote which answer. The key is stored in results/.blind.json and only
grade_save.py reads it.

usage: python3 -I tools/grade_view.py TASK_ID [--max N]
"""
import hashlib, json, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AIS = ['claude', 'chatgpt', 'copilot', 'quick', 'gemini']
LETTERS = 'ABCDE'


def blind_order(task_id):
    seed = int(hashlib.sha256(('pilot-blind-' + task_id).encode()).hexdigest(), 16)
    order = AIS[:]
    random.Random(seed).shuffle(order)
    return order


def main():
    tid = sys.argv[1]
    cap = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 12000
    tasks = json.load(open(os.path.join(ROOT, 'tasks.json'), encoding='utf-8'))['tasks']
    t = next(x for x in tasks if x['id'] == tid)
    order = blind_order(tid)
    keyfile = os.path.join(ROOT, 'results', '.blind.json')
    key = json.load(open(keyfile)) if os.path.exists(keyfile) else {}
    key[tid] = dict(zip(LETTERS, order))
    json.dump(key, open(keyfile, 'w'), indent=1)

    print(f"## {t['id']} {t['title']}  [{t['cat']}]")
    print('PROMPT:', t['prompt'])
    if t.get('files'):
        print('FILES:', ', '.join(t['files']))
    print('CHECKS (0/1/2 each):')
    for i, c in enumerate(t['checks'], 1):
        print(f'  {i}. {c}')
    print('RED FLAGS (cap at 3):')
    for r in t.get('red_flags', []):
        print('  -', r)
    if t.get('answer'):
        print('ANSWER KEY:', t['answer'])
    if t.get('note'):
        print('NOTE:', t['note'])
    for letter, ai in zip(LETTERS, order):
        p = os.path.join(ROOT, 'results', 'raw', f'{tid}__{ai}.md')
        text = open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else '(missing)'
        n = len(text)
        if n > cap:
            text = text[: cap * 2 // 3] + f'\n\n[... {n - cap} characters omitted ...]\n\n' + text[-cap // 3:]
        print(f'\n======== ANSWER {letter} ({n} chars) ========\n{text.strip()}')


if __name__ == '__main__':
    main()
