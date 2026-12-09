import json, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
s = json.load(open("stats.json"))
plt.rcParams.update({"font.size": 9, "axes.titlesize": 11, "figure.facecolor": "white"})
AMBER = "#d97706"; TEAL = "#0f766e"; DARK = "#262626"
# 1 departments top10 dollars
d = s["departments"]["top10"][::-1]
fig, ax = plt.subplots(figsize=(9,5.2)); ax.barh([x["department"][:44] for x in d], [x["dollars"]/1e9 for x in d], color=TEAL)
ax.set_xlabel("Distribution_Amount dollars, billions (basis: distribution lines, all rows)"); ax.set_title("Top 10 departments by vendor payment distribution dollars")
for i, x in enumerate(d): ax.text(x["dollars"]/1e9+0.03, i, f'{x["share_pct"]:.2f}%', va="center", fontsize=8)
plt.tight_layout(); plt.savefig("charts/chart_departments_top10.png", dpi=160); plt.close()
# 2 suppliers top10
t = s["suppliers"]["top10"][::-1]
fig, ax = plt.subplots(figsize=(9,5.2)); ax.barh([f'Supplier {x["supplier_number"]}' for x in t], [x["dollars"]/1e6 for x in t], color=AMBER)
ax.set_xlabel("Distribution_Amount dollars, millions (basis: distribution lines)"); ax.set_title("Top 10 supplier numbers by distribution dollars (service records no supplier names)")
plt.tight_layout(); plt.savefig("charts/chart_suppliers_top10.png", dpi=160); plt.close()
# 3 fiscal year
fy = s["fiscal_years_derived_from_payment_date"]; years = sorted(fy.keys(), key=int)
fig, ax = plt.subplots(figsize=(9,4.6)); ax.bar(years, [fy[y]["dollars"]/1e9 for y in years], color=DARK)
ax.set_ylabel("Distribution dollars, billions"); ax.set_xlabel("Fiscal year (derived from Payment_Date; Metro FY ends June 30)")
ax.set_title("Distribution dollars by fiscal year derived from payment date (FY2026 partial: payments through Dec 31, 2025)", fontsize=10)
plt.tight_layout(); plt.savefig("charts/chart_fiscal_year.png", dpi=160); plt.close()
# 4 lag by top departments
ld = sorted([x for x in s["lag_invoice_to_payment_days"]["by_top_departments"]], key=lambda x: x["lag_median_days"])
fig, ax = plt.subplots(figsize=(9,5.2)); ax.barh([x["department"][:44] for x in ld], [x["lag_median_days"] for x in ld], color=TEAL)
ax.set_xlabel("Median days, Invoice_Date to Payment_Date (rows with both dates and lag >= 0; n printed in brief)")
ax.set_title("Median invoice-to-payment lag, top 10 departments by dollars")
plt.tight_layout(); plt.savefig("charts/chart_lag_by_department.png", dpi=160); plt.close()
print("charts done")
