# Sources - Nashville Metro Vendor Payments brief, 2026-12-09

Single primary source for every figure: **Metro Vendor Payments table (Metro_Vendor_Payments_view, ArcGIS FeatureServer layer 0, table Metro_Vendor_Payments_tbl)**, Metropolitan Government of Nashville and Davidson County, https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Metro_Vendor_Payments_view/FeatureServer/0 - pulled 2026-12-09, server count 1,307,617, pulled rows 1,307,617 (data/vendor_payments_raw.csv, data/pull_log.json). All shares are derived from this service and labeled derived in the brief.

| Figure in brief | Fields | Basis |
|---|---|---|
| 1,307,617 rows; payment dates Jul 1, 2022 - Dec 31, 2025; 842,844 invoice numbers; 19,731 supplier numbers; 68 departments | All fields | All rows |
| Total distribution dollars $12,979,556,260.11; median line $200.00; mean $9,926.11 | Distribution_Amount | All rows (per-line amount) |
| Check_Amount trap: $135,426,372,089.99 summed across rows; $6,891,322,919.86 one row per payment number; 144,560 payment numbers; max 35,329 lines on one number | Check_Amount, Payment_Number, Payment_Date | Audit, code/audit.py |
| Internal control: distribution lines sum to Check_Amount within $0.02 for 219,742 of 244,995 payment-number-and-date groups (89.7%) | Distribution_Amount, Check_Amount, Payment_Number, Payment_Date | Audit, code/audit.py |
| Top supplier numbers (1585: $1,870,200,481.30, 14.41%; top 10: $5,220,157,581.69, 40.22%; top 100: $9,858,411,541.43, 75.95%) | Supplier_Number, Distribution_Amount | All rows, grouped by supplier number as recorded (no name field exists) |
| Top departments (MNPS $3,226,006,493.83, 24.85%; Administrative $2,582,575,191.43, 19.90%; Water and Sewer $1,751,407,519.18, 13.49%; top 3 share 58.25%; top 10 share 87.20%) | Department_Name, Distribution_Amount | All rows; 8 blank-name rows excluded from rankings |
| Fiscal years derived: FY2023 $3,380,057,111.94; FY2024 $3,578,479,482.41; FY2025 $3,838,879,670.80; FY2026 partial $2,182,139,994.96 | Payment_Date, Distribution_Amount | Fiscal year derived from Payment_Date, Metro FY ends June 30; FY2026 covers payments through Dec 31, 2025 only |
| Lag: median 30 days, p90 61 days, mean 38.1 days on 1,250,546 non-negative-lag rows; 57,071 negative-lag rows excluded | Invoice_Date, Payment_Date | Rows with both dates recorded and lag >= 0 |
| Administrative lag caveat: 56,477 of 95,511 rows record invoice after payment (median gap 2 days); median 12 days on remaining 39,034 rows | Department_Name, Invoice_Date, Payment_Date | Audit and build_stats |
| Negative lines: 20,286 rows, -$50,792,431.92; zero lines: 690 | Distribution_Amount | All rows |
| Human scale: $10,148,206.61 per day over the 1,279-day payment span; top 100 as about 1 in 197 supplier numbers | Total and span derived from Payment_Date range | Derived, labeled derived |

No second dataset is used. No figure is taken from any other publication. No supplier name is stated anywhere: the service records Supplier_Number only.
