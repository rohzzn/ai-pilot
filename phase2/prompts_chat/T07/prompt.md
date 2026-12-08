(For this chat: the files mentioned below are attached to this message instead of being in a folder. Wherever I ask you to save a file, create it as a downloadable file in this chat. Use only the attached files, and don't read, create or change anything in my mailbox, calendar, OneDrive or Teams.)

You're a revenue integrity analyst at Riverbend Children's Hospital. The hospital, payers, contracts and claims are all made up for a test.

The current folder has:
- claims.csv: 150,000 claim lines with 2025 dates of service
- remittances.csv: what the payers paid, line by line
- contracts/: our contracts with the three payers (PDF), plus fee_schedule_B.csv (Exhibit 1 of the Payer B contract)
- implant_invoices.csv: our invoice cost for implant lines
- control_totals.csv: control totals from the billing system
- appeal_history.csv: our past appeal outcomes by payer

Find the underpayments. Rules:
- Expected payment = what the contract allows for the line, minus the patient responsibility shown on the remittance.
- Add up all payments for a line. If a line was paid more than once for the identical amount, treat the repeats as duplicate payments (refunds we owe), not as payment.
- An underpayment is expected payment minus paid, when the difference is $1.00 or more.
- Today is January 15, 2026. Use each contract's appeal deadline.

Deliver:
1. underpayments.xlsx, built with formulas where practical, with these tabs: a reconciliation tab that ties your loaded data to control_totals.csv to the penny; underpayments by line; totals by payer and by cause; the ranked appeal list (still-appealable items, largest first); duplicate payments to refund; and a recovery forecast using each payer's historical appeal success rate.
2. cfo_summary.md (or .docx): a one-page summary for the CFO.

Explain any assumptions.
