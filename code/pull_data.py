import requests, json, time, csv, os
BASE = "https://services2.arcgis.com/HdTo6HJqh92wn4D8/ArcGIS/rest/services/Metro_Vendor_Payments_view/FeatureServer/0"
FIELDS = ["Operating_Unit","Supplier_Number","Invoice_Number","Distribution_Amount","Invoice_Date","Payment_Date","Payment_Number","Check_Amount","Department_Name","Department_Number","FID"]
s = requests.Session()
def get(url, params, tries=5):
    for i in range(tries):
        try:
            r = s.get(url, params=params, timeout=120)
            r.raise_for_status()
            j = r.json()
            if "error" in j: raise RuntimeError(str(j["error"]))
            return j
        except Exception as e:
            if i == tries-1: raise
            time.sleep(2*(i+1))
cnt = get(BASE+"/query", {"where":"1=1","returnCountOnly":"true","f":"json"})["count"]
print("server count", cnt, flush=True)
os.makedirs("data", exist_ok=True)
rows = 0; offset = 0
with open("data/vendor_payments_raw.csv","w",newline="",encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS); w.writeheader()
    while True:
        j = get(BASE+"/query", {"where":"1=1","outFields":",".join(FIELDS),"orderByFields":"FID","resultOffset":offset,"resultRecordCount":2000,"f":"json"})
        feats = j.get("features", [])
        if not feats: break
        for f in feats:
            a = f["attributes"]; w.writerow({k: a.get(k) for k in FIELDS})
        rows += len(feats); offset += len(feats)
        if rows % 100000 < 2000: print("pulled", rows, flush=True)
        if len(feats) < 2000: break
json.dump({"server_count":cnt,"pulled":rows,"source":BASE,"fields":FIELDS}, open("data/pull_log.json","w"), indent=1)
print("done server", cnt, "pulled", rows)
