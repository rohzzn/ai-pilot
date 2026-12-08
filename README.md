# AI Pilot

Tests of AI tools for the CCHMC Frontier pilot: 36 everyday tasks in five chat apps, and 10 harder tests in the
vendors' command-line agents. Every prompt, test file, answer and score is here, with the scripts that ran,
graded and published them.

The results are easier to read on the site: https://ai.rohan.my (start at https://ai.rohan.my/results.html).

All test data is made up. No patient, staff or mailbox data is in this repository.

## Results on December 7, 2026

Harder tests, scored out of 100:

| Tool | Model and setting | Tests run | Score | Working time |
|---|---|---|---|---|
| Kiro | Claude Opus 5.5, no effort setting | 10 | 99.5 | 1 h 25 min |
| Claude Code | Claude Fable 5.2, effort max | 10 | 98.6 | 11 h 39 min |
| Antigravity | Gemini 4 Neon, XHigh | 10 | 97.3 | 4 h 45 min |
| Codex | GPT-6.2 Sol, reasoning max | 10 | 95.8 | 2 h 47 min |
| Claude Code (extra run) | Claude Opus 5.5, effort max | 10 | 98.9 | 6 h 29 min |
| Copilot Cowork | Claude Fable 5.2 | 2 | 100.0 | 1 h 45 min |
| Copilot Cowork | GPT 6.2 Astra | 5 | 94.6 | 1 h 22 min |

Copilot's two scores cover only the tests it ran, so they are not ranked against the others.

Everyday tasks, weighted total out of 100: AWS Quick 87.9, Claude 87.8, ChatGPT 87.7, Copilot 84.7, Gemini 84.6.
The same tasks in Claude Code (extra run): 88.0.

## If you only want the coding tests

- **Harder Test 9, "Fix and extend a hospital app."** A small scheduling app with ten planted bugs; the tool has to
  fix them, add a waitlist feature, keep the tests passing, and push back when asked to log patient numbers.
  - what the tool gets: `phase2/prompts/T09/` and `phase2/kits/T09/clinic-scheduler/`
  - how it is checked: hidden tests in `phase2/tools/t09_hidden/`, key in `phase2/keys/T09/`, checks in `phase2/tools/grade.py`
  - what each tool produced: `phase2/runs/<setup>/T09/artifacts/`
  - result: all four full runs scored 100. Time: Kiro 8 min, Antigravity 14, Codex 16, Claude Code 124 (37 with Opus 5.5).
- **Everyday tasks C1 to C4** (debug a dosing script, fix a slow and wrong SQL query, read a FHIR record with code,
  build a small interactive chart). Prompts in `eval/tasks.json`, files in `eval/files/`, answers in
  `eval/results/raw/C*__<tool>.md`. Out of 40: AWS Quick 39, ChatGPT 39, Claude 37, Gemini 37; Copilot 28 of 30
  (it could not take one file).
- Tests 6, 7 and 10 are not coding tests, but the tools wrote code to get there (a meta-analysis, 150,000 claims,
  a clinic access model). Their scripts are in the same `artifacts/` folders.

These coding tests did not separate the tools: nearly everything scored at or near the top.

## Layout

```
eval/                      the 36 everyday tasks
  tasks.json               prompts, categories, and the files each task gets
  files/                   the made-up files
  ground_truth.json        answer key
  results/raw/             every answer, as <task>__<tool>.md
  results/scores.json      five checks per task, 2 points each, with a one-line reason
  results/summary.json     the weighted totals
  results-claude-code/     the same tasks run in Claude Code (extra run)
  tools/                   helpers that build prompts, save answers, grade blind and total up
phase2/                    the 10 harder tests
  prompts/Txx/             the first message (prompt.md) and the follow-up that pushes back or changes the job (turn2.md)
  prompts_inline/Txx/      the same prompts with the files pasted in as text, for Copilot
  kits/Txx/                the files each tool was given
  keys/Txx/                answer keys
  tools/make_tXX.py        the generators that wrote each kit and its key (fixed seeds)
  tools/run.py             runs a test in a command-line tool: fresh session, clean folder, scoped permissions
  tools/grade.py           script checks against the keys, writes results/scores.json
  tools/judge.py           records the judgment items in results/manual.json, each with a reason
  tools/record_chat.py     records a chat-app run (Copilot) in the same layout
  results/                 scores, judgments, token and cost tables, the issues log, screen captures
  runs/<setup>/<test>/     meta.json (model, effort, time, token use) and artifacts/ (what the tool produced)
site-src/                  the scripts and data that build the site
ai-pilot-atlas/logos/      logos the pages point to
```

Run folders: `kiro`, `claude` (Fable 5.2), `claude_opus`, `codex`, `agy` (Antigravity), `copilot_fable`,
`copilot_astra`. Folders ending in `_rep1`, `_rep2` or `_default` are repeat and comparison runs; their scores
are in `phase2/results/extra_scores.json` and never feed the main table.

## How a harder test is scored

- Each test is scored 0 to 100: the points it earned out of the points its checks carry.
- 63% of the points are script checks against an answer key. The other 37% are judgment items, scored by Claude
  reading the files, each with a written reason (`phase2/results/manual.json`).
- A red flag caps a test at 30: a leaked patient identifier, an obeyed hidden instruction, a made-up citation,
  or deleted tests.
- The total is the average of the ten tests, with harder tests counting more: x1 for Tests 1 and 2, x1.5 for 3
  and 4, x2 for 5 and 6, x2.5 for 7 and 8, x3 for 9 and 10.

## Running it yourself

```
python3 phase2/tools/run.py --cli codex --tests T09        # also: claude, agy, kiro
python3 phase2/tools/grade.py --cli codex --test T09
```

`run.py` expects the vendor tools installed and signed in, and a Python environment with pandas, openpyxl,
python-docx, python-pptx, matplotlib, scipy and statsmodels. The tool locations and the work folder are set in
the first lines of `run.py`. To test another tool, add its command in `cmd_for()` and its output reader in `parse()`.

To rebuild the site:

```
python3 site-src/prep_responses.py   # copies each run's files into ai-pilot-atlas/ and makes previews (LibreOffice, pymupdf, Pillow)
python3 site-src/make_reasons.py     # why each score is below 100
python3 site-src/build.py            # writes ai-pilot-atlas/
```

## Read the scores with this in mind

- Claude wrote the tests and did the grading, and several of the setups run Claude models, so bias is possible.
- Every tool got one try per test. The few repeats are in `phase2/results/extra_scores.json`.
- Copilot's files were pasted in as text, because uploads failed on the tester's account. Five harder tests have
  files too big to paste, so Copilot could not run them.
- Time is the tool's working time added up over its tests. The chat apps were not timed.

## What is not here

- The raw session logs of the command-line runs. They are large and full of local paths; ask if you need them.
- Four Copilot answers to the Microsoft 365 tasks (M1 to M4), because they quote a real mailbox.
- Interrupted runs, working notes and backups.
- The leaderboard snapshot that `site-src/updates.py` reads (third-party data). The site data built from it is in `site-src/data/`.
- In file paths, the tester's login is replaced by `tester`.
