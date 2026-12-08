Extra comparison run, started Dec 4, 2026, 04:04: Claude Code with Claude Opus 5.5 (claude-opus-5-5), effort max, all ten tests.
Asked for by the user after seeing that Kiro (AWS) runs the same model. Not one of the six official setups.

Same as the Claude Fable 5.2 run: tool and version (Claude Code 2.1.327), flags, effort, tools, time limits, prompts, two tests at a time.
Different:
- model: claude-opus-5-5 instead of claude-fable-5-2;
- launched from a Terminal window (tools/run_claude_opus.command) instead of from the grading session, so no parent-session
  environment; the harness plugin list has four built-in plugins instead of five (no cc-plugin-easel; neither run had extra tools);
- isolation is tighter, because the Fable run's answers already exist: this run cannot read ~/2026/phase2-runs/claude (or any
  other setup's folder), the earlier Claude transcripts under ~/.claude/projects, or other sessions' folders in the shared temp
  area; the harness keeps its own files under ~/2026/phase2-tmp/claude_opus/<test>;
- the 2,177 temp files the Fable runs left in /tmp/claude-504 were moved to runs/_shared_tmp_leftovers before the start.
The runner stops by itself, and starts no further tests, if the Claude plan reports a usage limit.

Finished Dec 4, 2026, 07:43:54 (3 h 39 min on the clock; about 6.5 hours of test time, two tests at a time).
- All ten tests completed, 21 turns, every turn exit 0, every turn on claude-opus-5-5. No usage limit: the plan's 7-day window
  went from 19% to 23% used. List-price cost by the CLI's own accounting: $120.04.
  (Corrected Dec 7: $231.64 was written here first. That added each test's messages together, but the CLI's figure is a
  running total for the session, so the last figure of each test is the test's cost.)
- Script checks graded (results/scores.json): 601.6 of 616 points. On the same checks Claude Code + Fable 5.2 has 606.1,
  Kiro 605.9, Antigravity 608.1 and Codex 594.6. The judgment items (361 points across the ten tests) are not scored yet.
- Access audit (tools/judging/tmp_audit.py claude_opus), 1,165 tool calls: none named another setup's folder, the evaluation
  folder, the archived leftovers or another session's folder. Every shared-temp item a test used was created during this run.
  The runner's key-path detector fired once, on Test 7: see T07/notes.txt.
- This run's own temp files are still in /tmp/claude-504 (lo_profile, recalc, work, before, checks, review_text, hrtext, rb_work
  and so on). Move them out before any further Claude Code run of these tests.

Regrade, Dec 4 afternoon: the grader now scales every test to 100 and 15 answer-key entries were widened (see the
"Key review, Dec 4" comments in tools/grade.py). This run's script checks are now 608.0 of 616; on the same checks
Antigravity has 614.0, Kiro 611.8, Claude Code + Fable 5.2 610.5 and Codex 606.0. The figures above are the earlier ones.
