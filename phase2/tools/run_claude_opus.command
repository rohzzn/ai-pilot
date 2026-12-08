#!/bin/zsh
# Phase 2 extra comparison run: Claude Code with Claude Opus 5.5 (effort max), all ten tests, two at a time.
export PATH="$HOME/.local/bin:$PATH"
cd "$HOME/2026/pilottest/phase2/tools" || exit 1
printf '\e]0;Phase 2: Claude Code + Opus 5.5\a'
clear
echo "Claude Code + Claude Opus 5.5 (effort max)   Tests 1 to 10, two at a time"
echo "Same tool, settings and time limits as the Claude Fable 5.2 run. Only the model is different."
echo ""
echo "Each line below is one step starting or ending. A test is finished when its line says DONE."
echo "Scores: http://127.0.0.1:8765/phase2.html#status (refreshes every few minutes)"
echo "To stop everything: press Ctrl-C here, or close this window."
echo ""
caffeinate -i "/usr/local/bin/python3" run.py --cli claude_opus --tests T01 T02 T03 T04 T05 T06 T07 T08 T09 T10 --jobs 2
echo ""
echo "Finished. You can close this window."
