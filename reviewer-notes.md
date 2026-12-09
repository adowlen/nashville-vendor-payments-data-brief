# Reviewer notes - Nashville Metro Vendor Payments brief, 2026-12-09

## Thesis (recorded BEFORE the full analysis, story gate section 13.1)
Nashville vendor payments are concentrated: a small share of supplier numbers and a small set of departments account for a large share of distribution dollars, and payment timing (invoice to payment days) varies by department.

## Claims most likely to be challenged
- Every dollar figure uses Distribution_Amount (per distribution line) as its basis. Check_Amount repeats across the lines sharing a payment number and payment numbers repeat across payment dates, so any check-amount sum is a multiple count; the brief states this before its first figure and the audit records the full test.
- Concentration is by supplier number only: the service carries no supplier name field, so a supplier number may aggregate many contracts or one standing arrangement, and no supplier is named or characterized anywhere in the package.
- Department names are used as recorded and are of different kinds (an operating department, a board, a debt function); the brief does not merge the Department_Name field with the Operating_Unit field (METRO_GG / METRO_MNPS).
- Lag figures exclude the 57,071 rows recording an invoice date after the payment date. Administrative alone holds 56,477 of them, so its printed 12-day median covers only 39,034 of its 95,511 rows and is flagged as not comparable at the point of use.
- Fiscal years are derived from Payment_Date (Metro FY ends June 30) and fiscal 2026 is partial: payment dates end December 31, 2025. The brief flags this wherever the year figures appear.
- No causal claim is made about why concentration or timing looks as it does.

## Surprises / incomplete checks
- Surprise 1: the check-amount trap is larger than expected. Summing Check_Amount across rows gives $135,426,372,089.99, about ten times the $12,979,556,260.11 distribution total, and payment numbers turn out to repeat across payment dates as well as across lines (one number carries 35,329 lines).
- Surprise 2: the internal control still reconciles. On a payment-number-and-payment-date basis, distribution lines sum to the recorded check amount within $0.02 for 89.7 percent of the 244,995 groups, consistent with lines composing payments.
- Surprise 3: invoice dates as recorded span 1991 to 2083 while every payment date sits inside July 2022 to December 2025; 34,356 invoice dates predate the payment window. The median lag (30 days) is unchanged when lags are restricted to 365 days or less.
- Surprise 4: Employee Benefit Board records a median lag of 0 days, with 56.6 percent of its rows showing the same invoice and payment date, while most large departments sit at a 29 to 30 day median.
- Incomplete check: what each large supplier number represents (contracts, benefit payments, debt arrangements) cannot be determined from this service, which records no supplier names, contract identifiers, or purchase descriptions. Flagged in the brief's alternative-explanations section and Who can act.
- First use of the Metro Vendor Payments table in this series - flagged per section 11.3.

## Cold-reader gate
- Completed 2026-12-09 by a fresh re-read of the finished brief only. Return: (1) Point: Nashville's vendor payment dollars are heavily concentrated (top 100 of 19,731 supplier numbers hold about 76 percent of $12.98 billion; top 3 departments over half), the typical line is $200 and is paid about 30 days after its invoice date, with one department's dates too inconsistently recorded to compare. (2) Most memorable number: 75.95 percent to the top 100 supplier numbers. (3) Bored/lost: the opening check-amount paragraphs, judged necessary. Point matches the recorded thesis in substance. No structure fix was needed; no figure changed. Story gate PASS.
