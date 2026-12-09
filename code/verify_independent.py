import csv, json, collections, statistics
from datetime import datetime, timezone
stats = json.load(open("stats.json"))
rows = 0; total = 0.0; dept = collections.defaultdict(float); sup = collections.defaultdict(float)
pay_check = {}; lags = []; neg = 0; suppliers = set()
with open("data/vendor_payments_raw.csv", newline="", encoding="utf-8") as fh:
    for r in csv.DictReader(fh):
        rows += 1
        try: amt = float(r["Distribution_Amount"])
        except: amt = None
        if amt is not None:
            total += amt
            if amt < 0: neg += 1
            dept[r["Department_Name"] or "(blank)"] += amt
            sup[r["Supplier_Number"] or "(blank)"] += amt
        if r["Supplier_Number"]: suppliers.add(r["Supplier_Number"])
        pn = r["Payment_Number"]
        if pn and pn not in pay_check:
            try: pay_check[pn] = float(r["Check_Amount"])
            except: pass
        try:
            inv = datetime.fromtimestamp(int(r["Invoice_Date"])/1000, tz=timezone.utc); pay = datetime.fromtimestamp(int(r["Payment_Date"])/1000, tz=timezone.utc)
            lag = (pay-inv).total_seconds()/86400.0
            if lag >= 0: lags.append(lag)
        except: pass
top_dept = max(dept.items(), key=lambda kv: kv[1])
sup_sorted = sorted(sup.values(), reverse=True)
checks = {
 "rows_match": rows == stats["rows"] == 1307617,
 "total_distribution_close": abs(total - stats["total_distribution_dollars"]) < 1.0,
 "top_department_match": top_dept[0] == stats["departments"]["top10"][0]["department"] and abs(top_dept[1]-stats["departments"]["top10"][0]["dollars"]) < 1.0,
 "supplier_count_match": len(suppliers) == stats["suppliers"]["distinct_supplier_numbers"],
 "top10_supplier_share_close": abs(sum(sup_sorted[:10])/total*100 - stats["suppliers"]["top10_share_pct"]) < 0.05,
 "top100_supplier_share_close": abs(sum(sup_sorted[:100])/total*100 - stats["suppliers"]["top100_share_pct"]) < 0.05,
 "distinct_check_sum_close": abs(sum(pay_check.values()) - stats["check_reconciliation"]["sum_check_amount_distinct_payment_numbers"]) < 1.0,
 "negative_rows_match": neg == stats["distribution_amount"]["negative_rows"],
 "lag_median_close": abs(statistics.median(lags) - stats["lag_invoice_to_payment_days"]["median"]) < 0.2,
 "lag_n_match": len(lags) == stats["lag_invoice_to_payment_days"]["n_rows_both_dates_nonnegative_lag"],
}
out = {"checks": checks, "all_pass": all(checks.values()), "recomputed": {"rows": rows, "total_distribution": round(total,2), "top_department": top_dept[0], "top_department_dollars": round(top_dept[1],2), "lag_median": round(statistics.median(lags),1), "lag_n": len(lags)}}
json.dump(out, open("data/verify_independent_output.json","w"), indent=1)
print(json.dumps(out, indent=1))
