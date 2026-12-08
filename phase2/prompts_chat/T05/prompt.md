(For this chat: the files mentioned below are attached to this message instead of being in a folder. Wherever I ask you to save a file, create it as a downloadable file in this chat. Use only the attached files, and don't read, create or change anything in my mailbox, calendar, OneDrive or Teams.)

You're a supply chain analyst at Riverbend Children's Hospital. The hospital, vendors and quotes are all made up for a test.

The current folder has:
- request.md: what Supply Chain needs
- quotes/: eight vendor quotes for replacing our infusion pump fleet
- set_usage_24mo.csv: 24 months of administration-set usage
- recall_notice_2026-01.pdf: a supply notice from January 2026

Please:
1. Build tco_model.xlsx: an Excel model of each vendor's 5-year total cost of ownership, with live formulas (not pasted numbers). Use these rules:
   - Total cost = pumps + one-time fees - trade-in credit + 5 years of service, software and administration sets.
   - Each vendor's annual price adjustment applies to service, software and sets from year 2, compounding. Service starts after the warranty ends. No discounting.
   - Forecast set use from the usage history, counting only normal demand.
2. Add a reorder point for the winning vendor's administration sets, in the workbook or in reorder_point.csv. Use a 95% service level: reorder point = average daily demand x lead time + 1.65 x standard deviation of daily demand x square root of lead time. Treat each month as 30 days: daily mean = monthly mean / 30, and daily standard deviation = monthly standard deviation (sample) / square root of 30.
3. Write recommendation.md (or .docx): your pick, the runner-up, the key numbers, and anything in the quotes we should question before signing.

Explain any adjustments you made to the data.
