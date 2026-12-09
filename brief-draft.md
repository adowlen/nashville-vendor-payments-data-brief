# Nashville Metro vendor payments: the top 100 supplier numbers hold 75.95 percent of distribution dollars

**One-line summary:** Across 1,307,617 vendor payment distribution lines with payment dates from July 1, 2022 to December 31, 2025, Metro Nashville recorded $12,979,556,260.11 in distribution dollars, and 100 of the 19,731 supplier numbers in the table (0.51 percent, derived) account for $9,858,411,541.43 of it (75.95 percent, derived), while the top 3 of 68 departments account for 58.25 percent (derived) and the median line is $200.00 against a mean of $9,926.11.

Start with what this dataset counts, because one of its fields cannot be read the obvious way. Machine Readable pulled the full Metro Vendor Payments table from Metro Nashville's ArcGIS service on December 9, 2026; the pulled row count matches the server's own count exactly (1,307,617). One row is one distribution line on a vendor payment record: it carries a supplier number, an invoice number, a distribution amount, an invoice date, a payment date, a payment number, a check amount, a department name and number, and one of two operating units (METRO_GG on 658,073 rows, METRO_MNPS on 649,544 rows). The service records no supplier name field, only Supplier_Number, so this brief names no supplier: concentration below is by supplier number, exactly as recorded.

The check amount is not a spending total, and this brief never treats it as one. Check_Amount is recorded per payment and repeats on every distribution line that shares a payment number: summing it across all rows gives $135,426,372,089.99, about ten times the distribution total. Payment numbers also repeat across payment dates (a single payment number carries up to 35,329 lines; there are 144,560 distinct payment numbers but 244,995 payment-number-and-payment-date groups). Every dollar figure in this brief therefore uses Distribution_Amount, the per-line amount, as its basis, and states that basis at the point of use. As an internal control, on a payment-number-and-payment-date basis the distribution lines sum to the recorded Check_Amount within two cents for 219,742 of 244,995 groups (89.7 percent, derived), which is consistent with distribution lines composing payments; the remaining groups are one reason check amounts are not used as totals anywhere here. Full test results are in the package audit (code/audit.py, data/audit_output.txt).

## Concentration by supplier number

The table records 19,731 distinct supplier numbers. Ranked by distribution dollars (basis: Distribution_Amount, all rows):

- Supplier number 1585: $1,870,200,481.30 - 14.41 percent of all distribution dollars, on 1,382 lines.
- Supplier number 2206: $877,711,351.07 - 6.76 percent, on 1,485 lines.
- Supplier number 797647: $516,126,897.28 - 3.98 percent, on 2,904 lines.
- Supplier number 216: $385,338,778.66 - 2.97 percent, on 8,828 lines.
- Supplier number 6217: $325,973,797.61 - 2.51 percent, on 253 lines.

The top 10 supplier numbers together account for $5,220,157,581.69 (40.22 percent, derived), and the top 100 account for $9,858,411,541.43 (75.95 percent, derived). The other side of the same distribution: the median distribution line is $200.00 and the mean is $9,926.11, so the dollar total is carried by a small number of large lines while the typical line is small. The table also records 20,286 negative distribution lines (1.55 percent of rows, derived), summing to -$50,792,431.92, and 690 zero-dollar lines; negative and zero lines are included in every total as recorded.

Human scale (derived): the $12,979,556,260.11 distribution total over the 1,279-day payment-date span averages $10,148,206.61 per day, and the top 100 supplier numbers are about 1 in every 197 supplier numbers in the table (each derived from the figures above).

## Concentration by department

The table records 68 distinct department names; 8 rows record no department name (all carry Department_Number 80) and appear in no department ranking. Ranked by distribution dollars (basis: Distribution_Amount, all rows; share of the total in parentheses, derived):

- MNPS: $3,226,006,493.83 (24.85 percent; 647,648 lines).
- Administrative: $2,582,575,191.43 (19.90 percent; 95,511 lines).
- Water and Sewer: $1,751,407,519.18 (13.49 percent; 79,378 lines).
- Employee Benefit Board: $1,072,805,010.03 (8.27 percent; 4,587 lines).
- Debt Service: $1,040,091,577.63 (8.01 percent; 826 lines).

The top 3 departments account for 58.25 percent of distribution dollars, the top 5 for 74.52 percent, and the top 10 for 87.20 percent (each derived). Dollar rank and line count name different departments: MNPS is first in both dollars and lines, but Debt Service is fifth in dollars on only 826 lines, while Parks records 57,666 lines for $256,088,269.47 (1.97 percent). Department names are the service's own Department_Name values, used as recorded; the department field and the operating-unit field are separate fields in the service and are not merged here.

By fiscal year derived from Payment_Date (Metro's fiscal year ends June 30, so a payment dated July 2022 through June 2023 is fiscal 2023; derivation labeled derived): fiscal 2023 records $3,380,057,111.94 on 351,626 lines, fiscal 2024 records $3,578,479,482.41 on 379,542 lines, fiscal 2025 records $3,838,879,670.80 on 384,087 lines, and fiscal 2026 records $2,182,139,994.96 on 192,362 lines. Fiscal 2026 is a partial year in this table: payment dates run only through December 31, 2025, the midpoint of that fiscal year, so its total is not comparable to the full years before it.

## Invoice to payment timing

Every row records both an invoice date and a payment date. The lag used here is Payment_Date minus Invoice_Date in days, computed on the 1,250,546 rows where the recorded lag is zero or positive; the median lag on those rows is 30 days, the 90th percentile is 61 days, and the mean is 38.1 days (derived). The remaining 57,071 rows record an invoice date after the payment date and are excluded from every lag figure and counted here and in Methods.

By department (top 10 by dollars; median lag on that department's non-negative-lag rows, with the row count):

- Nashville Department of Transportation: median 30 days, 90th percentile 78 days (28,159 rows).
- Water and Sewer: median 30 days, 90th percentile 71 days (79,335 rows).
- MNPS: median 30 days, 90th percentile 71 days (647,601 rows).
- Parks: median 29 days (57,636 rows). General Services: median 29 days (78,108 rows).
- Sports Authority: median 28 days (899 rows). Convention Center Authority: median 23 days (12,645 rows).
- Debt Service: median 18 days (824 rows).
- Administrative: median 12 days on its 39,034 non-negative-lag rows - with a recording pattern stated in full below.
- Employee Benefit Board: median 0 days (4,567 rows); 56.6 percent of its rows record the same invoice and payment date (derived).

Two recording patterns bound what these lag figures can say. First, Administrative: 56,477 of its 95,511 rows (59.1 percent, derived) record an invoice date after the payment date, with a median gap of 2 days after, concentrated in a small set of supplier numbers; its 12-day median describes only the remaining 39,034 rows and is not comparable to departments where nearly all rows carry a non-negative lag. Second, invoice dates as recorded span March 3, 1991 to August 20, 2083: 34,356 rows record an invoice date before July 1, 2022 (the first payment date in the table), 190 record one after December 31, 2025, and 4,441 rows record a lag over 365 days. The headline medians are insensitive to those rows (the median is 30 days whether or not lags are restricted to 365 days or less), but any mean or percentile above the median is affected by them, and the 90th percentile is printed with that caveat attached.

## What this might mean

One reading of the pattern is that Metro's vendor payment dollars move through a small set of channels: 100 supplier numbers carry about three quarters of the dollars, 3 departments carry well over half, and a large share of those dollars sits in functions the table names Administrative, Employee Benefit Board, and Debt Service alongside the school system and the water utility. On that reading, the payment table is less a picture of thousands of comparable purchases than of a long tail of small lines (median $200.00) attached to a small number of very large recurring payment relationships, and the 30-day median invoice-to-payment lag is the timing of the typical line rather than of the typical dollar.

The strongest alternative explanation is that the table mixes unlike payment types in one file: distribution lines for debt service, benefit payments, utility operations, and school purchases follow different processes, are recorded under department names of different kinds (an operating department, a board, a debt function), and a supplier number can aggregate many contracts or one standing arrangement, so concentration by supplier number may describe how Metro organizes payment processing rather than how many distinct vendors it buys from. A second alternative is recording practice: the check-amount repetition, the reused payment numbers, the invoice dates recorded after payment dates in Administrative, and invoice dates recorded decades outside the payment window all show that fields in this service do not all carry the meaning their names suggest, and part of any department or timing pattern could be how payments were recorded rather than how they moved. The dataset alone cannot separate these readings, and this brief does not.

## Who can act

- **Metro Department of Finance**, which administers Metro payments and the budget: the lever is publishing, alongside this table, the supplier name that corresponds to each supplier number and a field guide stating what Check_Amount and Payment_Number each identify, so the concentration figures here can be read against named payees and a stated payment key. Cost class: low-cost operational change. Outcome measure: the fields and documentation of this service on a later pull.
- **Metro Council Budget and Finance Committee**, which reviews department budgets: the lever is requesting, for the departments and supplier numbers named here, the contract or arrangement each large supplier number represents, so a share of dollars can be read against what was bought. Cost class: low-cost operational change. Outcome measure: the committee record of the request, and the reporting published in response.
- **Metro Nashville open data program (data.nashville.gov / NashvilleOpenData)**, which publishes this service: the lever is documenting the payment-number reuse, the check-amount repetition across distribution lines, and the out-of-window invoice dates in the service metadata, so a reader does not sum the check field or read invoice dates at face value. Cost class: low-cost operational change. Outcome measure: the service metadata and field completeness on a later pull.

## Methods

- Snapshot: Metro Vendor Payments table (Metro_Vendor_Payments_view, ArcGIS FeatureServer layer 0, table Metro_Vendor_Payments_tbl), Metropolitan Government of Nashville and Davidson County, pulled December 9, 2026; server count 1,307,617, pulled rows 1,307,617. Payment dates recorded: July 1, 2022 to December 31, 2025.
- Unit: one row is one distribution line on a vendor payment record. Line counts are not payment counts and not invoice counts: the table records 144,560 distinct payment numbers, 244,995 payment-number-and-payment-date groups, and 842,844 distinct invoice numbers.
- Basis: Distribution_Amount, the per-line amount, is the basis for every dollar total and share. Check_Amount is recorded per payment and repeats across the lines sharing a payment number; it is never summed across rows in this brief. The audit's duplication test and the payment-group reconciliation (89.7 percent of payment-number-and-payment-date groups reconciling within $0.02) are recorded in verification.md and data/audit_output.txt.
- Suppliers: the service records Supplier_Number only and no supplier name field; no supplier is named anywhere in this brief, and concentration is by supplier number as recorded (19,731 distinct numbers).
- Departments: Department_Name as recorded (68 distinct names); 8 rows record no department name and are excluded from department rankings only. Fiscal years are derived from Payment_Date with the Metro fiscal year ending June 30 and are labeled derived wherever used; fiscal 2026 is partial (payments through December 31, 2025).
- Lag: Payment_Date minus Invoice_Date in days. Lag figures use the 1,250,546 rows with a non-negative recorded lag; the 57,071 rows recording an invoice date after the payment date are excluded from lag figures and counted at the point of use, with Administrative's concentration of them (56,477 rows) stated where its median appears. Invoice dates as recorded include 34,356 before July 1, 2022 and 190 after December 31, 2025.
- Negative and zero amounts: 20,286 rows record a negative Distribution_Amount (-$50,792,431.92 in total) and 690 record zero; all are included in dollar totals as recorded, and Distribution_Amount is recorded on every row (no nulls in any field except the 8 blank department names).
- Small counts: every department lag median is printed with its row count; all top-10 department lag groups carry 824 or more rows, above the 30-row floor set for this brief.
- Causality: no causal claim is made. The brief describes recorded distribution dollars and recorded date differences; it does not attribute any figure to procurement practice, contract structure, or payment policy, because the service records none of those.
- Full audit, join-hygiene, and verification records: verification.md and sources.md in this package; every figure reproduces from data/vendor_payments_raw.csv.
