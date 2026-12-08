#!/bin/bash
# Merge the saved card with the full message now on the clipboard into results/raw/ID__AI.md
pbpaste > /Users/tester/2026/pilottest/eval/results/raw/.msg.md
python3 -I - "$1" "$2" <<'PY'
import sys, os
raw = '/Users/tester/2026/pilottest/eval/results/raw/'
card = open(raw + '.card.md', encoding='utf-8', errors='replace').read().strip()
msg = open(raw + '.msg.md', encoding='utf-8', errors='replace').read().strip()
out = msg if card[:60] in msg else (card + '\n\n' + msg)
open(raw + f'{sys.argv[1]}__{sys.argv[2]}.md', 'w', encoding='utf-8').write(out + '\n')
os.remove(raw + '.card.md'); os.remove(raw + '.msg.md')
print(f'{sys.argv[1]}__{sys.argv[2]}: {len(out.encode())} bytes (card {len(card.encode())} + msg {len(msg.encode())}) | ' + ' '.join(out.split())[:90])
PY
