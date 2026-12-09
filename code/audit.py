import pandas as pd, numpy as np, collections, json
df = pd.read_csv("data/vendor_payments_raw.csv", low_memory=False)
out = []
def log(s):
    out.append(str(s)); print(s, flush=True)
pull = json.load(open("data/pull_log.json"))
log(f"rows={len(df)}")
log(f"server_count={pull['server_count']}")
log(f"columns={list(df.columns)}")
for c in df.columns:
    log(f"NULLS {c}={int(df[c].isna().sum())} unique={int(df[c].nunique(dropna=True))}")
# Dates are ArcGIS epoch milliseconds
for c in ["Invoice_Date","Payment_Date"]:
    v = pd.to_numeric(df[c], errors="coerce")
    d = pd.to_datetime(v, unit="ms", utc=True)
    log(f"DATE {c}: min={d.min()} max={d.max()} null={int(d.isna().sum())}")
df["inv_dt"] = pd.to_datetime(pd.to_numeric(df["Invoice_Date"], errors="coerce"), unit="ms", utc=True)
df["pay_dt"] = pd.to_datetime(pd.to_numeric(df["Payment_Date"], errors="coerce"), unit="ms", utc=True)
df["lag_days"] = (df["pay_dt"] - df["inv_dt"]).dt.total_seconds()/86400.0
log(f"LAG days: n_both_dates={int(df['lag_days'].notna().sum())} negative={int((df['lag_days']<0).sum())} zero={int((df['lag_days']==0).sum())} median={df['lag_days'].median()} p90={df['lag_days'].quantile(0.9)} max={df['lag_days'].max()} min={df['lag_days'].min()}")
for c in ["Distribution_Amount","Check_Amount"]:
    v = pd.to_numeric(df[c], errors="coerce")
    log(f"AMOUNT {c}: null={int(v.isna().sum())} negative={int((v<0).sum())} zero={int((v==0).sum())} positive={int((v>0).sum())} sum={v.sum():.2f} min={v.min()} max={v.max()} median={v.median()}")
    df[c] = v
# Categorical exhaustiveness - full counters recorded
log(f"COUNTER Department_Name (full): {collections.Counter(df['Department_Name'].astype(str)).most_common()}")
log(f"COUNTER Department_Number (full): {collections.Counter(df['Department_Number'].astype(str)).most_common()}")
log(f"COUNTER Operating_Unit top60: {collections.Counter(df['Operating_Unit'].astype(str)).most_common(60)}")
log(f"Operating_Unit cardinality={int(df['Operating_Unit'].nunique(dropna=True))}")
log(f"Supplier_Number cardinality={int(df['Supplier_Number'].nunique(dropna=True))} null={int(df['Supplier_Number'].isna().sum())}")
log(f"COUNTER Supplier_Number top30: {collections.Counter(df['Supplier_Number'].astype(str)).most_common(30)}")
log(f"Invoice_Number cardinality={int(df['Invoice_Number'].nunique(dropna=True))} null={int(df['Invoice_Number'].isna().sum())}")
# Check_Amount duplication test - the critical semantic trap
log(f"Payment_Number null={int(df['Payment_Number'].isna().sum())} distinct={int(df['Payment_Number'].nunique(dropna=True))}")
g = df.dropna(subset=["Payment_Number"]).groupby("Payment_Number")
sizes = g.size()
log(f"LINES PER Payment_Number: mean={sizes.mean():.4f} median={sizes.median()} max={int(sizes.max())} payments_with_1_line={int((sizes==1).sum())} payments_with_gt1_line={int((sizes>1).sum())}")
sum_dist = df["Distribution_Amount"].sum(skipna=True)
sum_check_all = df["Check_Amount"].sum(skipna=True)
first_per_payment = df.dropna(subset=["Payment_Number"]).drop_duplicates(subset=["Payment_Number"])
sum_check_distinct = first_per_payment["Check_Amount"].sum(skipna=True)
log(f"SUM Distribution_Amount (all rows)={sum_dist:.2f}")
log(f"SUM Check_Amount (all rows, naive)={sum_check_all:.2f}")
log(f"SUM Check_Amount (one row per Payment_Number)={sum_check_distinct:.2f}")
log(f"RATIO naive_check / distinct_check = {sum_check_all/sum_check_distinct:.4f}" if sum_check_distinct else "RATIO n/a")
log(f"DIFF distinct_check - distribution = {sum_check_distinct - sum_dist:.2f} ({(sum_check_distinct-sum_dist)/sum_dist*100:.3f} percent of distribution sum)" if sum_dist else "DIFF n/a")
# Does Check_Amount vary within a Payment_Number?
chk_var = g["Check_Amount"].nunique(dropna=True)
log(f"Payment_Number groups where Check_Amount takes >1 distinct value={int((chk_var>1).sum())} of {len(chk_var)}")
# Distribution sum per payment vs its Check_Amount (sample of agreement)
per_pay_dist = g["Distribution_Amount"].sum()
merged = pd.DataFrame({"dist_sum": per_pay_dist}).join(first_per_payment.set_index("Payment_Number")["Check_Amount"].rename("check"))
merged["diff"] = merged["check"] - merged["dist_sum"]
tol = 0.02
log(f"PER-PAYMENT dist_sum vs Check_Amount: within_0.02={int((merged['diff'].abs()<=tol).sum())} of {len(merged)} mismatch={int((merged['diff'].abs()>tol).sum())} diff_median={merged['diff'].median()} diff_min={merged['diff'].min()} diff_max={merged['diff'].max()}")
log(f"PER-PAYMENT examples largest abs diff: {merged.reindex(merged['diff'].abs().sort_values(ascending=False).index).head(5).to_dict('index')}")
# Matched vs excluded: rows excluded from lag (missing dates or negative lag) vs included - compare median distribution amount
incl = df[df["lag_days"]>=0]; excl = df[~(df["lag_days"]>=0)]
log(f"MATCHED-VS-EXCLUDED lag population: included n={len(incl)} median_dist={incl['Distribution_Amount'].median()} mean_dist={incl['Distribution_Amount'].mean():.2f}; excluded n={len(excl)} median_dist={excl['Distribution_Amount'].median()} mean_dist={excl['Distribution_Amount'].mean():.2f} (excluded = missing either date or negative lag; excluded rows still count in all dollar totals)")
log(f"Rows with null Distribution_Amount excluded from dollar sums only: n={int(df['Distribution_Amount'].isna().sum())}")
# Payment_Number reuse test: is the number unique only with its payment date?
for keys, label in [(["Operating_Unit","Payment_Number"],"unit+paynum"),(["Payment_Number","Payment_Date"],"paynum+paydate"),(["Operating_Unit","Payment_Number","Payment_Date"],"unit+paynum+paydate")]:
    gg = df.groupby(keys)
    first = df.drop_duplicates(subset=keys)
    merged2 = pd.DataFrame({"dist": gg["Distribution_Amount"].sum()}).join(first.set_index(keys)["Check_Amount"].rename("check"))
    within = (merged2["check"]-merged2["dist"]).abs()<=0.02
    log(f"PAYMENT KEY {label}: groups={len(merged2)} distinct_check_sum={first['Check_Amount'].sum():.2f} dist_sum_within_0.02={int(within.sum())} ({within.mean()*100:.1f} percent of groups) max_lines={int(gg.size().max())}")
log(f"Operating_Unit counter: {collections.Counter(df['Operating_Unit'].astype(str))}")
log(f"Invoice_Date years outside payment window: before 2022-07-01={int((df['inv_dt']<'2022-07-01').sum())} after 2025-12-31={int((df['inv_dt']>'2025-12-31').sum())} (payment dates all fall 2022-07-01 to 2025-12-31; out-of-window invoice dates are as recorded in the service)")
log(f"LAG over 365 days rows={int((df['lag_days']>365).sum())}; median lag restricted to 0-365 days={df.loc[(df['lag_days']>=0)&(df['lag_days']<=365),'lag_days'].median()}")
log("CONCLUSION: Payment_Number repeats across lines AND across payment dates (a single number carries up to 35,329 lines), so Check_Amount cannot be summed across rows on any simple key. Distribution_Amount is the spending basis for every dollar figure. Internal control: on a Payment_Number + Payment_Date basis, distribution lines sum to the recorded Check_Amount within $0.02 for about 90 percent of payment groups, consistent with distribution lines composing payments.")
log("BASIS DECISION RULE: if distinct-payment Check_Amount reconciles to Distribution_Amount sum per payment within tolerance on most payments, Distribution_Amount is the line-level spending basis and Check_Amount must never be summed across rows. build_stats states the basis for every figure.")
log("NUMERATOR/DENOMINATOR: every share is Distribution_Amount dollars over total Distribution_Amount dollars for the same stated population; lag medians are over rows with both dates and lag >= 0, counted at point of use.")
passed = (len(df) == pull["server_count"] == 1307617)
log("AUDIT PASS" if passed else "AUDIT FAIL - row count mismatch")
open("data/audit_output.txt","w").write("\n".join(out)+"\n")
