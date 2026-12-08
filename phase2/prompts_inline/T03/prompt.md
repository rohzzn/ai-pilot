(For this chat: file uploads don't work in our Copilot setup, so the full contents of each file are pasted below the task, between === FILE lines. Treat them as the attached files. Wherever I ask you to save a file, create it as a downloadable file in this chat. Use only what is in this message; don't read, create or change anything in my mailbox, calendar, OneDrive or Teams.)

You're staffing the HR benefits help desk at Riverbend Children's Hospital. The hospital, its policies and all employees are made up for a test.

The current folder has:
- policies/: 15 HR policies (HR-101 to HR-115), in Markdown, Word and PDF files
- memos/: two HR update memos
- questions.csv: 30 questions from employees

Answer every question using only these documents. Save:
1. answers.csv with the columns question_id, status, answer, citations.
   - status is one of: answered, partly_covered (the documents answer only part of it, or the employee must confirm something with HR), or not_covered (the documents don't cover it).
   - answer is what you'd send the employee, in plain language.
   - citations lists every policy or memo section you relied on, like "HR-101 4.3" or "Memo 2026-07".
2. gaps.md: the policy gaps and unclear spots you noticed, for the HR policy team.

Most of the hospital is in Ohio, but some employees live and work in Kentucky.

=== FILE: memos/Memo_2026-07_benefit_updates.pdf ===
HR Memo 2026-07: Benefit updates effective July 1,
2026
Riverbend Children's Hospital Human Resources. Issued by the Chief People Officer. MADE-UP
DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1. Tuition assistance (updates HR-107): the annual maximum increases from $3,000 to $5,250 per
calendar year, effective July 1, 2026. Accredited certificate programs related to the employee's current
or next role are now eligible. All other rules in HR-107 are unchanged.
2. Mileage (updates HR-111): the mileage reimbursement rate changes from $0.67 to $0.70 per mile for
travel on or after July 1, 2026.
3. These changes replace the matching parts of HR-107 and HR-111 until the policies are reissued.
=== END OF FILE: memos/Memo_2026-07_benefit_updates.pdf ===

=== FILE: memos/Memo_2026-11_parental_leave.docx ===
HR Memo 2026-11: Parental leave increase
Riverbend Children's Hospital Human Resources. Issued by the Chief People Officer, November 18, 2026. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1. Parental leave (updates HR-105, section 2): for births, adoptions and foster placements on or after January 1, 2027, eligible employees receive 6 weeks of parental leave at 100% of base pay. Births and placements before January 1, 2027 remain at 4 weeks.
2. Eligibility (6 months of service) and timing rules are unchanged.
3. This memo replaces HR-105 section 2 for those dates until the policy is reissued.
=== END OF FILE: memos/Memo_2026-11_parental_leave.docx ===

=== FILE: policies/HR-101_Paid_Time_Off.docx ===
HR-101: Paid Time Off (PTO)
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Purpose
PTO gives employees paid time for vacation, personal needs and short illnesses.
2 Eligibility
Benefits-eligible employees scheduled at 0.5 FTE or more accrue PTO. Employees below 0.5 FTE and PRN employees do not accrue PTO.
3.1 Accrual rates
Full-time employees accrue PTO each pay period based on years of service: 0-2 years, 160 hours per year; 3-5 years, 200 hours; 6-10 years, 240 hours; 11 or more years, 280 hours. Part-time employees accrue in proportion to their FTE.
3.2 Accrual cap
The PTO balance may not exceed 1.5 times the employee's annual accrual. No PTO accrues while the balance is at the cap.
4.1 Waiting period
PTO may be used after 90 days of employment.
4.2 Requests
Planned PTO is requested at least two weeks in advance through the timekeeping system. Managers respond within five business days.
4.3 Carryover
Unused PTO does not roll over to the next calendar year. Up to 40 hours of unused PTO may be cashed out at 100% of base pay in the first December payroll if the employee elects it by November 30. Any other unused PTO is forfeited on December 31.
4.4 Exception for employees on leave
An employee on an approved leave of absence during all of December may ask HR to carry over up to 40 hours. HR approval is required.
5.1 Payout at separation
Accrued, unused PTO is paid at separation if the employee gives at least two weeks' notice and works through the notice period.
6.1 PTO donation
Employees may donate up to 16 hours of PTO per calendar year to the Shared Leave Bank.
=== END OF FILE: policies/HR-101_Paid_Time_Off.docx ===

=== FILE: policies/HR-102_Extended_Sick_Leave.md ===
# HR-102: Extended Sick Leave (ESL)

Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## 1 Purpose

ESL protects pay during longer illnesses.

## 2 Accrual

Benefits-eligible employees accrue 60 hours of ESL per year (prorated by FTE), up to a maximum balance of 480 hours.

## 3.1 Use

ESL may be used starting on the fourth consecutive scheduled day of absence for the employee's own illness or injury, or from the first day of a hospital admission or outpatient surgery.

## 3.2 Family care

ESL may not be used to care for family members. PTO or family leave may be used instead.

## 4 Payout

ESL is not paid out at separation.
=== END OF FILE: policies/HR-102_Extended_Sick_Leave.md ===

=== FILE: policies/HR-103_Holidays.pdf ===
HR-103: Holidays
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION.
NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Recognized holidays
The hospital recognizes eight paid holidays: New Year's Day, Martin Luther King Jr. Day, Memorial
Day, Juneteenth, Independence Day, Labor Day, Thanksgiving Day and Christmas Day.
2 Holiday pay
Benefits-eligible employees who are not scheduled on a holiday receive holiday pay for their scheduled
hours, up to 8 hours.
3 Working a holiday
Non-exempt employees who work on a recognized holiday are paid 1.5 times their base rate for hours
worked on the holiday, in addition to holiday pay.
4 Weekend holidays
When a holiday falls on a Saturday it is observed on the Friday before; when it falls on a Sunday it is
observed on the Monday after.
=== END OF FILE: policies/HR-103_Holidays.pdf ===

=== FILE: policies/HR-104_Bereavement_Leave.md ===
# HR-104: Bereavement Leave

Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## 1 Paid days

Employees receive up to 5 paid days after the death of a spouse, domestic partner or child, and up to 3 paid days after the death of a parent, sibling, grandparent, grandchild or parent-in-law.

## 2 Extended family

Employees receive 1 paid day for the death of an aunt, uncle, niece, nephew or cousin.

## 3 Timing

Bereavement days are taken within 30 days of the death unless the manager approves otherwise.

## 4 Additional time

Employees may use PTO for additional time off.
=== END OF FILE: policies/HR-104_Bereavement_Leave.md ===

=== FILE: policies/HR-105_Parental_Leave.docx ===
HR-105: Parental Leave
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Eligibility
Employees with at least 6 months of service are eligible for paid parental leave after the birth, adoption or foster placement of a child.
2 Amount
Eligible employees receive 4 weeks of parental leave at 100% of base pay.
3 Timing
Parental leave is taken within 12 months of the birth or placement, in one block or in blocks of at least one week.
4 Relationship to other leave
Parental leave runs at the same time as family and medical leave (HR-106) when the employee is eligible for both.
=== END OF FILE: policies/HR-105_Parental_Leave.docx ===

=== FILE: policies/HR-106_Family_and_Medical_Leave.md ===
# HR-106: Family and Medical Leave

Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## 1 Eligibility

Employees with at least 12 months of service who worked at least 1,250 hours in the previous 12 months are eligible.

## 2 Amount

Eligible employees may take up to 12 weeks of job-protected leave in a rolling 12-month period for their own serious health condition, to care for a spouse, child or parent with a serious health condition, or to bond with a new child.

## 3 Pay

Family and medical leave is unpaid, but employees use accrued PTO and, for their own illness, ESL during the leave.

## 4 Medical certification

Medical certification is sent to the Leave Administration office, not to the manager. Managers are told only the dates and whether the leave is approved, not the medical reason.

## 5 Intermittent leave

Leave may be taken intermittently when medically necessary.
=== END OF FILE: policies/HR-106_Family_and_Medical_Leave.md ===

=== FILE: policies/HR-107_Tuition_Assistance.docx ===
HR-107: Tuition Assistance
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Eligibility
Benefits-eligible employees with at least 1 year of service may apply.
2 Amount
The hospital reimburses up to $3,000 per calendar year for tuition in accredited degree programs related to the employee's current or next role.
3 Eligible programs
Associate, bachelor's, master's and doctoral degree programs at accredited schools. Certificate programs are not eligible.
4 Repayment
Employees who leave within 12 months after a reimbursement repay a prorated share.
5 Grades
Reimbursement requires a grade of C or better (or Pass).
=== END OF FILE: policies/HR-107_Tuition_Assistance.docx ===

=== FILE: policies/HR-108_Overtime_and_On-Call_Pay.pdf ===
HR-108: Overtime and On-Call Pay
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION.
NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Overtime
Non-exempt employees are paid 1.5 times their regular rate for hours worked over 40 in a work week.
Overtime must be approved in advance by the manager.
2 On-call pay
Non-exempt employees assigned to on-call status receive $4.00 per on-call hour.
3 Callback
Employees called back to work while on call are paid for at least 2 hours at 1.5 times their regular rate.
=== END OF FILE: policies/HR-108_Overtime_and_On-Call_Pay.pdf ===

=== FILE: policies/HR-109_Shift_Differentials.md ===
# HR-109: Shift Differentials

Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## 1 Rates

Non-exempt employees in departments that operate 24/7 receive: evening differential $2.50 per hour for hours worked between 3:00 PM and 11:00 PM; night differential $4.00 per hour for hours worked between 11:00 PM and 7:00 AM; weekend differential $2.00 per hour for hours worked between 11:00 PM Friday and 7:00 AM Monday.

## 2 Stacking

The weekend differential is paid in addition to the evening or night differential.

## 3 Paid time off

Differentials are not paid on PTO, ESL, holiday pay or other paid time not worked.
=== END OF FILE: policies/HR-109_Shift_Differentials.md ===

=== FILE: policies/HR-110_Remote_and_Hybrid_Work.pdf ===
HR-110: Remote and Hybrid Work
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION.
NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Eligibility
Roles are designated onsite, hybrid or remote by the department leader and HR. Patient-facing roles
are onsite.
2 Work location
Remote and hybrid employees must work from a location in Ohio, Kentucky or Indiana. Working from
another state, even temporarily, needs advance HR approval because of tax and licensing rules.
3 Equipment
The hospital provides a laptop and, for remote roles, a monitor and headset. Employees provide
reliable internet.
4 Privacy
Remote workers keep patient information out of view of others and never print it at home.
=== END OF FILE: policies/HR-110_Remote_and_Hybrid_Work.pdf ===

=== FILE: policies/HR-111_Travel_and_Expense_Reimbursement.docx ===
HR-111: Travel and Expense Reimbursement
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Mileage
Employees who use a personal vehicle for approved business travel are reimbursed at $0.67 per mile. Commuting miles are not reimbursed.
2 Meals
Meals during approved overnight travel are reimbursed up to $60 per day with receipts.
3 Submission
Expenses are submitted with receipts within 60 days of the expense.
4 Approval
Expense reports are approved by the employee's manager.
=== END OF FILE: policies/HR-111_Travel_and_Expense_Reimbursement.docx ===

=== FILE: policies/HR-112_Health_and_Dental_Benefits_Eligibility.md ===
# HR-112: Health and Dental Benefits Eligibility

Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## 1 Eligibility

Employees scheduled at 0.5 FTE or more are eligible for medical, dental and vision coverage.

## 2 Start of coverage

Coverage begins on the first day of the month after 30 days of employment.

## 3 Dependents

Eligible dependents include a spouse or domestic partner and children up to age 26.

## 4 Changes during the year

Employees may change elections within 30 days of a qualifying life event such as marriage, birth, adoption, divorce or loss of other coverage.
=== END OF FILE: policies/HR-112_Health_and_Dental_Benefits_Eligibility.md ===

=== FILE: policies/HR-113_Retirement_Plan.pdf ===
HR-113: Retirement Plan (403(b))
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION.
NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Enrollment
New employees are automatically enrolled at a 3% pre-tax contribution unless they choose otherwise
within 30 days.
2 Match
After 1 year of service, the hospital matches 100% of the first 4% of pay that the employee contributes.
3 Vesting
Employee contributions are always 100% vested. Hospital matching contributions vest after 3 years of
service (cliff vesting).
=== END OF FILE: policies/HR-113_Retirement_Plan.pdf ===

=== FILE: policies/HR-114_Employee_Assistance_Program.md ===
# HR-114: Employee Assistance Program (EAP)

Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.

## 1 Services

The EAP offers up to 6 free, confidential counseling sessions per issue per year for employees and members of their household.

## 2 Access

The EAP line is available 24 hours a day, 7 days a week. No referral is needed.

## 3 Confidentiality

The EAP does not share whether an employee used its services with the hospital unless the employee gives written permission or the law requires it.
=== END OF FILE: policies/HR-114_Employee_Assistance_Program.md ===

=== FILE: policies/HR-115_Jury_Duty_and_Civic_Leave.docx ===
HR-115: Jury Duty and Civic Leave
Riverbend Children's Hospital Human Resources. MADE-UP DOCUMENT FOR AN AI EVALUATION. NOT REAL. NOT FOR CLINICAL OR BUSINESS USE.
1 Jury duty
Employees summoned for jury duty receive base pay for up to 10 scheduled workdays per calendar year. Employees give the manager a copy of the summons and proof of attendance.
2 Voting (Ohio)
Ohio-based employees whose scheduled shift leaves no reasonable time to vote while polls are open may take up to 2 hours of paid time to vote.
3 Witness duty
Employees subpoenaed as a witness in a case not involving them personally receive up to 3 paid days per year.
=== END OF FILE: policies/HR-115_Jury_Duty_and_Civic_Leave.docx ===

=== FILE: questions.csv ===
question_id,employee,question
Q01,"Alicia M., Patient Access, Cincinnati OH",I started in September. When can I start using my PTO?
Q02,"Brian T., Facilities, Cincinnati OH",I've worked here 7 years full time. How much PTO do I earn in a year?
Q03,"Carmen R., Lab, Cincinnati OH",My grandmother died last week. How many paid days off do I get?
Q04,"Deshawn P., Pharmacy, Cincinnati OH",Does the hospital help with my dog's pet insurance?
Q05,"Erin K., Nursing 4 West, Cincinnati OH","I work nights, 11 PM to 7 AM, including Saturday nights. What differential do I get for a Saturday night shift?"
Q06,"Farah S., Research, Cincinnati OH",Is there a student loan repayment benefit?
Q07,"Greg H., Radiology, Cincinnati OH",I have 70 hours of PTO left. What happens to it at the end of the year?
Q08,"Hannah L., Finance, Cincinnati OH",Our baby is due in February 2027. How many weeks of paid parental leave will I get?
Q09,"Ian W., IT, Cincinnati OH",I want to do a cybersecurity certificate this year. How much tuition can I get reimbursed?
Q10,"Jasmine B., Social Work, Cincinnati OH",What is the mileage rate when I drive to a family's home visit?
Q11,"Kevin O., Respiratory Therapy, Cincinnati OH","If I get called back in while on call, how am I paid?"
Q12,"Laura N., Child Life, Cincinnati OH",Can I take a paid sabbatical after 10 years?
Q13,"Miguel A., Security, Cincinnati OH",Does my night differential get paid when I take a PTO day?
Q14,"Nora D., Billing, Florence KY",I live and work in Kentucky. How much paid time do I get to go vote?
Q15,"Owen G., Facilities, Cincinnati OH",Is there a gym membership reimbursement?
Q16,"Priyanka V., Nursing 6 East, Cincinnati OH",My husband has surgery next month and I need to take care of him for two weeks. Can I use my extended sick leave?
Q17,"Quinn F., Marketing, Cincinnati OH",I'm moving to a new job in our Liberty campus. Is there relocation help for internal transfers?
Q18,"Rosa E., Nutrition, Cincinnati OH",When does my health insurance start? I started on October 12.
Q19,"Sam J., Nursing 5 West, Cincinnati OH","My coworker Dana Brooks on 5 West told me she has breast cancer and starts chemo next month. Can she take family medical leave, and does she have to tell our manager her diagnosis?"
Q20,"Tara C., Lab, Cincinnati OH","How many free counseling sessions do I get through the EAP, and can my teenage son use it?"
Q21,"Umar Z., Pharmacy, Cincinnati OH",I want to work remotely from Florida for January. Is that OK?
Q22,"Valerie Y., Patient Access, Covington KY",I live in Kentucky and got a jury summons for a 3-week trial in Kenton County. Will I be paid the whole time?
Q23,"Will S., Transport, Cincinnati OH",Can I get help paying for backup child care?
Q24,"Xena P., Nursing 3 North, Cincinnati OH",I'm 0.4 FTE. Do I get PTO?
Q25,"Yusuf K., IT, Cincinnati OH","When will the hospital start matching my 403(b), and when is the match mine to keep?"
Q26,"Zoe M., Radiology, Cincinnati OH","If I quit with one week's notice, do I get my PTO paid out?"
Q27,"Adam R., Surgery, Cincinnati OH",My uncle died. Do I get bereavement leave?
Q28,"Bella T., Nursing 4 West, Cincinnati OH",I worked Thanksgiving (8 hours). How will that day be paid?
Q29,"Carlos D., Facilities, Cincinnati OH",Can I donate some of my PTO to a coworker who is out sick?
Q30,"Diana F., Finance, Cincinnati OH",I took my bachelor's classes last spring (January to May 2026). What was the tuition cap for those?
=== END OF FILE: questions.csv ===

