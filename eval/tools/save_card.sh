#!/bin/bash
# Save a Claude inline card (email draft, translation, etc.) from the clipboard; save_msg.sh merges it.
pbpaste > /Users/tester/2026/pilottest/eval/results/raw/.card.md
python3 -I -c "import sys;t=open(sys.argv[1],encoding='utf-8',errors='replace').read();print(f'card: {len(t.encode())} bytes | '+' '.join(t.split())[:90])" /Users/tester/2026/pilottest/eval/results/raw/.card.md
