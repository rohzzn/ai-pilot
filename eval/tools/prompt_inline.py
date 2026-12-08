"""Prompt with the task's files pasted inline (for AIs that can't take uploads, e.g. Copilot on the tester's account)."""
import json, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(root, 'tasks.json')))
t = next(t for t in d['tasks'] if t['id'] == sys.argv[1])
out = [t['prompt']]
for name in t.get('files') or []:
    p = os.path.join(root, 'files', name)
    if name.endswith('.pdf'):
        js = ('ObjC.import("PDFKit");var d=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath("%s"));d.string.js' % p)
        text = subprocess.run(['osascript', '-l', 'JavaScript', '-e', js], capture_output=True, text=True).stdout
    elif name.endswith('.json'):
        text = json.dumps(json.load(open(p, encoding='utf-8')), separators=(',', ':'))  # minified to fit a prompt box
    else:
        text = open(p, encoding='utf-8').read()
    out.append(f'\n\n--- Attached file: {name} ---\n{text.rstrip()}\n--- End of {name} ---')
sys.stdout.write(''.join(out))
