import pandas as pd, numpy as np, json, collections
df = pd.read_csv("data/vendor_payments_raw.csv", low_memory=False)
df["Distribution_Amount"] = pd.to_numeric(df["Distribution_Amount"], errors="coerce")
df["Check_Amount"] = pd.to_numeric(df["Check_Amount"], errors="coerce")
df["inv_dt"] = pd.to_datetime(pd.to_numeric(df["Invoice_Date"], errors="coerce"), unit="ms", utc=True)
df["pay_dt"] = pd.to_datetime(pd.to_numeric(df["Payment_Date"], errors="coerce"), unit="ms", utc=True)
df["lag_days"] = (df["pay_dt"] - df["inv_dt"]).dt.total_seconds()/86400.0
# Metro fiscal year ends June 30, derived from Payment_Date: FY = year of payment if month<=6 else year+1
pm = df["pay_dt"].dt.month; py = df["pay_dt"].dt.year
df["fiscal_year_derived"] = np.where(pm<=6, py, py+1)
total = float(df["Distribution_Amount"].sum(skipna=True))
rows = len(df)
def pct(x): return round(float(x)/total*100, 2) if total else None
# departments
dept = df.groupby(df["Department_Name"].fillna("(blank)")).agg(dollars=("Distribution_Amount","sum"), rows=("Distribution_Amount","size"), lag_median=("lag_days","median")).reset_index()
# lag median needs non-negative lag only; recompute properly
lag_ok = df[df["lag_days"]>=0]
dept_lag = lag_ok.groupby(lag_ok["Department_Name"].fillna("(blank)"))["lag_days"].agg(["median", lambda s: s.quantile(0.9), "count"])
dept_top = []
for _, r in df.groupby(df["Department_Name"].fillna("(blank)"))["Distribution_Amount"].sum().sort_values(ascending=False).head(10).items():
    name = _; sub = lag_ok[lag_ok["Department_Name"].fillna("(blank)") == name]["lag_days"]
    dept_top.append({"department": str(name), "dollars": round(float(r),2), "share_pct": pct(r), "rows": int((df["Department_Name"].fillna("(blank)")==name).sum()), "lag_median_days": (round(float(sub.median()),1) if len(sub) else None), "lag_p90_days": (round(float(sub.quantile(0.9)),1) if len(sub) else None), "lag_n": int(len(sub))})
dept_all_count = int(df["Department_Name"].nunique(dropna=True))
top3_share = pct(sum(d["dollars"] for d in dept_top[:3])); top5_share = pct(sum(d["dollars"] for d in dept_top[:5])); top10_share = pct(sum(d["dollars"] for d in dept_top))
# suppliers (by number only; no name field in service)
sup = df.groupby(df["Supplier_Number"].fillna("(blank)"))["Distribution_Amount"].sum().sort_values(ascending=False)
sup_rows = df.groupby(df["Supplier_Number"].fillna("(blank)")).size()
n_sup = int(df["Supplier_Number"].nunique(dropna=True))
def share_top(k): return round(float(sup.head(k).sum())/total*100,2)
supplier_top = [{"supplier_number": str(i), "dollars": round(float(v),2), "share_pct": pct(v), "rows": int(sup_rows[i])} for i, v in sup.head(10).items()]
# fiscal years
fy = {}
for y, sub in df.dropna(subset=["fiscal_year_derived"]).groupby("fiscal_year_derived"):
    fy[str(int(y))] = {"rows": int(len(sub)), "dollars": round(float(sub["Distribution_Amount"].sum(skipna=True)),2), "share_pct": round(float(sub["Distribution_Amount"].sum(skipna=True))/total*100,2)}
# check amount reconciliation
first_pp = df.dropna(subset=["Payment_Number"]).drop_duplicates(subset=["Payment_Number"])
sum_check_distinct = float(first_pp["Check_Amount"].sum(skipna=True)); sum_check_all = float(df["Check_Amount"].sum(skipna=True))
sizes = df.dropna(subset=["Payment_Number"]).groupby("Payment_Number").size()
lag = lag_ok["lag_days"]
stats = {
 "dataset": "Metro Vendor Payments table (Metro_Vendor_Payments_view, ArcGIS FeatureServer layer 0, table Metro_Vendor_Payments_tbl), Metropolitan Government of Nashville and Davidson County",
 "snapshot_date": "2026-12-09",
 "rows": rows,
 "server_count": json.load(open("data/pull_log.json"))["server_count"],
 "unit": "one row = one distribution line on a vendor payment record as published. A Payment_Number can carry multiple distribution lines. Supplier_Number is a number only; the service carries no supplier name field, so no supplier is named in this brief.",
 "basis": "Distribution_Amount (per distribution line) is the spending basis for every dollar total and share in this brief. Check_Amount is recorded per payment and repeats across the lines sharing a Payment_Number, so Check_Amount is never summed across rows; it is summed only over one row per Payment_Number for the reconciliation in check_reconciliation.",
 "total_distribution_dollars": round(total,2),
 "distribution_amount": {"null": int(df["Distribution_Amount"].isna().sum()), "negative_rows": int((df["Distribution_Amount"]<0).sum()), "negative_dollars": round(float(df.loc[df["Distribution_Amount"]<0,"Distribution_Amount"].sum()),2), "zero_rows": int((df["Distribution_Amount"]==0).sum()), "median": round(float(df["Distribution_Amount"].median()),2), "mean": round(float(df["Distribution_Amount"].mean()),2), "max": round(float(df["Distribution_Amount"].max()),2), "min": round(float(df["Distribution_Amount"].min()),2), "negative_share_of_rows_pct": round(float((df["Distribution_Amount"]<0).mean()*100),3)},
 "check_reconciliation": {"sum_check_amount_all_rows_naive": round(sum_check_all,2), "sum_check_amount_distinct_payment_numbers": round(sum_check_distinct,2), "distinct_payment_numbers": int(df["Payment_Number"].nunique(dropna=True)), "payment_number_null_rows": int(df["Payment_Number"].isna().sum()), "mean_lines_per_payment_number": round(float(sizes.mean()),4), "payment_numbers_with_multiple_lines": int((sizes>1).sum()), "max_lines_per_payment_number": int(sizes.max()), "note": "Payment_Number repeats across payment dates as well as across lines, so no Check_Amount sum is a spending total. On a Payment_Number + Payment_Date basis there are 244,995 groups; their one-row-per-group Check_Amount sum is 11,527,381,244.39 and distribution lines sum to the group Check_Amount within $0.02 for 219,742 groups (89.7 percent, audit). Distribution_Amount remains the basis for every dollar figure."},
 "operating_units": {"distinct": int(df["Operating_Unit"].nunique(dropna=True)), "rows_by_unit": {str(k): int(v) for k, v in df["Operating_Unit"].value_counts().items()}, "dollars_by_unit": {str(k): round(float(v),2) for k, v in df.groupby("Operating_Unit")["Distribution_Amount"].sum().items()}},
 "invoice_date_anomalies": {"invoice_dates_before_2022_07_01": int((df["inv_dt"]<"2022-07-01").sum()), "invoice_dates_after_2025_12_31": int((df["inv_dt"]>"2025-12-31").sum()), "lag_over_365_days_rows": int((df["lag_days"]>365).sum()), "lag_median_0_to_365_days": round(float(df.loc[(df["lag_days"]>=0)&(df["lag_days"]<=365),"lag_days"].median()),1)},
 "date_ranges": {"invoice_date_min": str(df["inv_dt"].min()), "invoice_date_max": str(df["inv_dt"].max()), "payment_date_min": str(df["pay_dt"].min()), "payment_date_max": str(df["pay_dt"].max()), "invoice_null": int(df["inv_dt"].isna().sum()), "payment_null": int(df["pay_dt"].isna().sum())},
 "departments": {"distinct_departments": dept_all_count, "top10": dept_top, "top3_share_pct": top3_share, "top5_share_pct": top5_share, "top10_share_pct": top10_share},
 "suppliers": {"top10_dollars": round(float(sup.head(10).sum()),2), "top100_dollars": round(float(sup.head(100).sum()),2), "distinct_supplier_numbers": n_sup, "top10": supplier_top, "top1_share_pct": share_top(1), "top10_share_pct": share_top(10), "top100_share_pct": share_top(100), "top10_count_share_of_suppliers_pct": round(10/n_sup*100,3) if n_sup else None, "top100_count_share_of_suppliers_pct": round(100/n_sup*100,3) if n_sup else None},
 "fiscal_years_derived_from_payment_date": fy,
 "lag_invoice_to_payment_days": {"n_rows_both_dates_nonnegative_lag": int(len(lag_ok)), "negative_lag_rows": int((df["lag_days"]<0).sum()), "missing_date_rows": int(df["lag_days"].isna().sum()), "median": round(float(lag.median()),1), "p90": round(float(lag.quantile(0.9)),1), "mean": round(float(lag.mean()),1), "by_top_departments": [d for d in dept_top if d["lag_n"]>=30]},
 "human_scale_derived": {}
}
# human scale: per payment-date year span - use total per day over payment date range days, and top supplier framing
span_days = (df["pay_dt"].max() - df["pay_dt"].min()).days
stats["human_scale_derived"] = {"payment_date_span_days": int(span_days), "total_distribution_per_day_over_span": round(total/span_days,2) if span_days else None, "one_in_x_suppliers_top100_note": f"Top 100 of {n_sup} supplier numbers"}
json.dump(stats, open("stats.json","w"), indent=1)
print(json.dumps({k: stats[k] for k in ["rows","total_distribution_dollars"]}, indent=1))
print("top dept", dept_top[0]); print("supplier top10 share", stats["suppliers"]["top10_share_pct"], "top100", stats["suppliers"]["top100_share_pct"])
print("lag median", stats["lag_invoice_to_payment_days"]["median"], "p90", stats["lag_invoice_to_payment_days"]["p90"])
print("fy keys", sorted(fy.keys()))
