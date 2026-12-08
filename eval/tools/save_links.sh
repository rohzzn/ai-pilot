#!/bin/bash
# Append the links now on the clipboard to results/raw/ID__AI.md
f="/Users/tester/2026/pilottest/eval/results/raw/$1__$2.md"
n=$(pbpaste | grep -c '^- ')
if [ "$n" -gt 0 ]; then printf '\n\n---\n**Links shown with the answer (captured from the page):**\n' >> "$f"; pbpaste >> "$f"; echo >> "$f"; fi
echo "$1__$2: appended $n links"
