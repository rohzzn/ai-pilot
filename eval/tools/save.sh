#!/bin/bash
# Save the clipboard as one answer: save.sh TASK AI  -> results/raw/TASK__AI.md ; prints size and a short preview
f="/Users/tester/2026/pilottest/eval/results/raw/$1__$2.md"
pbpaste > "$f"
python3 -I -c "import sys;t=open(sys.argv[1],encoding='utf-8',errors='replace').read();print(f'{sys.argv[2]}: {len(t.encode())} bytes | '+' '.join(t.split())[:90])" "$f" "$1__$2"
