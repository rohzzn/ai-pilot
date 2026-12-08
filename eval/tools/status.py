"""Grid of saved answers; flags answers that are a prompt (failed copy) or tiny."""
import json, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tasks = json.load(open(os.path.join(root, 'tasks.json')))['tasks']
ais = ['claude', 'chatgpt', 'copilot', 'quick', 'gemini']
prompts = [' '.join(t['prompt'].split())[:80] for t in tasks]
done = missing = 0; flags = []
print('task  ' + ' '.join(f'{a:>8}' for a in ais))
for t in tasks:
    row = []
    for a in ais:
        p = os.path.join(root, 'results', 'raw', f"{t['id']}__{a}.md")
        if os.path.exists(p):
            txt = open(p, encoding='utf-8', errors='replace').read(); flat = ' '.join(txt.split())
            n = len(txt.encode()); done += 1; row.append(f'{n:>8}')
            if any(flat.startswith(pp) for pp in prompts) or n < 150:
                flags.append(f"{t['id']}__{a} ({n} bytes): " + flat[:70])
        else:
            missing += 1; row.append(f'{"-":>8}')
    print(f"{t['id']:<5} " + ' '.join(row))
print(f'\n{done} saved, {missing} missing')
for f in flags: print('FLAG', f)
