# Analysis pipeline (reproduces every number in the board packet)

This is revision 2, which reflects the CFO update: the FY27 budget is cut 20% to $1,920,000, and Developmental Pediatrics closes on July 1, 2027. The previous version of the packet and its facts are in `archive_v1/`.

Run these from the project folder, in order:

1. `python3 work/analysis.py .` reads `appointments.csv` and `staffing_by_month.csv` and writes `work/baseline.json`. This holds clinic-level FY25/FY26 counts (Eastgate C27 + C41 merged), monthly counts by clinic, and the data checks.
2. `python3 work/facts.py .` writes `work/facts.json`, the single source of truth. It runs the scenario model and optimiser in `work/model.py`, which applies the budget cut and the closure. It reads `archive_v1/facts_v1.json` for the before/after comparison.
3. Build the workbook, then evaluate it:
   - `python3 work/build_xlsx.py . work/access_model_raw.xlsx` builds the workbook with live formulas.
   - `python3 work/xleval.py work/access_model_raw.xlsx access_model.xlsx work/xl_values.json` evaluates every formula and stores the results, so any viewer shows values. Excel recalculates on open.
4. Build the documents. All their numbers come from `work/display.py`, which formats `facts.json`.
   - `python3 work/build_deck.py board_deck.pptx`
   - `python3 work/build_memo.py board_memo.docx`
   - `python3 work/build_rollout.py rollout_plan.docx`
5. Run the checks:
   - `python3 work/verify_xlsx.py .` confirms the workbook formulas equal the Python model.
   - `python3 work/verify_consistency.py . access_model.xlsx board_deck.pptx board_memo.docx rollout_plan.docx` confirms every number in the documents exists in the workbook.
   - `python3 work/scan_stale.py . board_deck.pptx board_memo.docx rollout_plan.docx` looks for version-1 figures left behind.
6. `python3 work/build_board_qa.py board_qa.md` writes the answers to the board chair's six questions. Every figure it quotes is a formula on the workbook's Board_QA sheet. `build_xlsx.py` also writes the expected values to `work/board_qa_expect.json`, and `verify_xlsx.py` checks them. To include the answers in the consistency check, add `board_qa.md` as an extra argument to `verify_consistency.py`.
7. `python3 work/build_changes.py changes.md` writes the change log. It reruns the first two checks and records their results.

`work/wireframe.py` draws approximate slide previews for layout review, because PowerPoint and LibreOffice were not available in the sandbox.

Made-up data for a test.
