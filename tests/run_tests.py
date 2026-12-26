#!/usr/bin/env python3
"""Static verification for Mizan ERP (single-file SAMPLE portfolio app)."""
import csv, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

# structure / ids
for i in ["branchSel","monthSel","globalSearch","bellBtn","langBtn","sideNav","app","foot","menuBtn"]:
    check(f"id #{i}", f'id="{i}"' in html)
# key functions & views
for fn in ["seed","post","bal","typeBal","pl","checks","vHome","vDash","vAcc","vSales",
           "vPurch","vInv","vTreas","vHR","vReports","vSettings","render","payrollRows","aging","barChart"]:
    check(f"function {fn}", f"function {fn}" in html)
# modules present
for m in ["dashboard","accounting","sales","purchases","inventory","treasury","hr","reports","settings"]:
    check(f"module {m}", m in html)
# no external deps; only portfolio/GitHub links allowed
urls = re.findall(r'https?://[^\s"\'<>]+', html)
allowed = ("https://ahmedezzat72.github.io/", "https://github.com/ahmedezzat72")
check("no external URLs except portfolio/GitHub", all(u.startswith(allowed) for u in urls))
check("no CDN/script src", "<script src" not in html and "<link" not in html)
# responsive
for bp in ["max-width:900px","max-width:520px","viewport-fit=cover","safe-area-inset","100dvh"]:
    check(f"responsive {bp}", bp in html)
check("44px touch targets", "min-height:44px" in html)
check("16px inputs", "font-size:16px" in html)
check("tables scroll internally", ".tblwrap{overflow-x:auto" in html)
# honest positioning
for phrase in ["SAMPLE", "Ahmed Ezzat Ahmed", "not Odoo", "localStorage"]:
    check(f"honesty: {phrase}", phrase in html or phrase in readme)
check("no Odoo branding claim", "Odoo experience is claimed" in html)
# opening entry balanced (from sample-data.csv)
rows = list(csv.DictReader((ROOT / "sample-data.csv").open(encoding="utf-8")))
d = sum(float(r["opening_debit_egp"]) for r in rows)
c = sum(float(r["opening_credit_egp"]) for r in rows)
check(f"opening balances balanced ({d:,.0f} = {c:,.0f})", d == c and d > 0)
check("18 accounts in CSV", len(rows) == 18)
# seed journal entries are constructed balanced: every E(...) call pairs equal amounts pattern
check("seed uses balanced post guard", "Math.abs(d-c)>0.01" in html)
check("reset sample data", "resetBtn" in html and "S=seed()" in html)
check("kanban view", "kanban" in html)
check("csv export + print", "mizan-report-" in html and "window.print" in html)
check("preview.svg exists", (ROOT / "preview.svg").exists())

print(f"\n{('ALL PASS' if not fails else str(len(fails))+' FAILURES')}")
sys.exit(1 if fails else 0)
