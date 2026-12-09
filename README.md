# Nashville Metro Vendor Payments - Where the Distribution Dollars Sit, Jul 2022 - Dec 2025 (Machine Readable brief, 2026-12-09)

Analysis of Metro Nashville's Metro Vendor Payments table (1,307,617 distribution lines, payment dates July 1, 2022 to December 31, 2025, pulled 2026-12-09): how distribution dollars concentrate by supplier number and department, and how invoice-to-payment timing varies by department. All dollar figures use the per-line Distribution_Amount as their basis; the service's Check_Amount repeats across the lines of a payment and is never summed across rows. The service records supplier numbers only, so no supplier is named.

## Contents
- brief-draft.md - the brief
- stats.json - every figure in the brief
- sources.md - per-figure source audit
- verification.md - pre-flight audit record, methods checklist, verification ledger, story gate
- reviewer-notes.md - thesis (recorded before analysis) and challenge list
- charts/ - four data charts (matplotlib)
- hero.png - generated illustration with composited headline
- code/ - pull_data.py, audit.py, build_stats.py, charts.py, verify_independent.py, hero_composite.py
- data/ - vendor_payments_raw.csv.gz (1,307,617 rows; gunzip to vendor_payments_raw.csv - the uncompressed CSV exceeds GitHub's file-size limit, so the repo carries the gzipped form), audit_output.txt, pull_log.json, verify_independent_output.json

## Dependencies (matches code imports, sync gate section 10.3)
- pull_data.py: requests (plus standard library json, time, csv, os)
- audit.py: pandas, numpy (plus standard library json, collections)
- build_stats.py: pandas, numpy (plus standard library json, collections)
- charts.py: matplotlib (plus standard library json)
- verify_independent.py: standard library only (csv, json, collections, statistics, datetime)
- hero_composite.py: Pillow (plus standard library glob)

## Reproduce
python3 code/pull_data.py && python3 code/audit.py && python3 code/build_stats.py && python3 code/verify_independent.py && python3 code/charts.py

## License
Brief text and derived data products: CC BY 4.0 (see LICENSE). Underlying records are Metro Nashville government open data.

## Reuse and citation
Please cite: Machine Readable, "Nashville Metro vendor payments: the top 100 supplier numbers hold 75.95 percent of distribution dollars" (2026-12-09), https://github.com/adowlen/nashville-vendor-payments-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
