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
allowed = ("https://ahmedezzat72.github.io/", "https://github.com/ahmedezzat72",
           "https://cdn.sheetjs.com/", "https://cdn.jsdelivr.net/npm/exceljs")
check("no external URLs except portfolio/GitHub/CDN libs", all(u.startswith(allowed) for u in urls))
check("CDN libs SheetJS+ExcelJS", "cdn.sheetjs.com" in html and "exceljs" in html)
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


# --- phase 1 real-use features ---
for phrase in ["mizan-ws-registry-v1","mizan-ws-data-","loadRegistry","switchWs","emptyState",
               "الاستيراد الذكي","IMPORT_TYPES","mapColumns","parseCSV","runImport","exportExcel",
               "ExcelJS","SpreadsheetML","exportBackup","restoreFile","backupBanner","dataWarningBanner",
               "البيانات غير مضمونة بالكامل","data is not fully guaranteed",
               "الحسابات السحابية قريبًا","Cloud accounts (coming soon)","Supabase",
               "ابدأ بإدخال بياناتك","payMethodSel","wsManagerHtml"]:
    check(f"phase1: {phrase}", phrase in html or phrase in readme)
check("workspace isolation keys", 'wsKey(id){return "mizan-ws-data-"+id}' in html)
check("demo migration from v1", "mizan-erp-v1" in html and "Demo | تجريبي" in html)
check("import types complete", all(k in html for k in
      ["sales:{","purchases:{","journal:{","items:{","customers:{","suppliers:{","employees:{"]))
check("export sheets complete", all(k in html for k in
      ["Summary","Trial Balance","Journal","Inventory","Cust Aging","Supp Aging","Payroll"]))
check("no fake cloud login", "signInWithPassword" not in html and "supabase.createClient" not in html)

# --- logic checks via Node on pure functions ---
import shutil, subprocess, tempfile, os
pure = re.search(r"//PURE-START(.*?)//PURE-END", html, re.S)
check("pure functions block", bool(pure))
if pure and shutil.which("node"):
    js = pure.group(1) + """
const assert=(n,c)=>{console.log((c?"PASS ":"FAIL ")+n);if(!c)process.exitCode=1};
assert("arabic digits", num("١٢٣٤")==1234);
assert("thousands sep arabic", num("١٬٢٣٤٫٥")==1234.5);
assert("thousands sep latin", num("1,234.50")==1234.5);
assert("parentheses negative", num("(500)")===-500);
const m=mapColumns(["المبلغ","التاريخ","العميل","الضريبة","الخصم","التحصيل","الصنف","الكمية","السعر","الفرع"],
  ["date","customer","item","qty","price","amount","tax","discount","collected","branch"]);
assert("synonym mapping unordered", m.amount===0&&m.date===1&&m.customer===2&&m.tax===3&&m.discount===4&&m.collected===5);
assert("synonym mapping item/qty/price", m.item===6&&m.qty===7&&m.price===8&&m.branch===9);
const m2=mapColumns(["supplier","amount","paid","branch"],["supplier","amount","paid","branch"]);
assert("english mapping", m2.supplier===0&&m2.paid===2);
const csv=parseCSV("التاريخ;العميل;المبلغ\\n2026-12-01;عميل أ;١٬٠٠٠\\n2026-12-02;عميل ب;2000");
assert("csv semicolon+arabic", csv.length===3&&num(csv[1][2])===1000);
const g=groupJournal([
 {ref:"1",date:"2026-12-01",memo:"قبض",account:"الخزينة",debit:5000,credit:0},
 {ref:"1",date:"2026-12-01",memo:"قبض",account:"إيرادات المبيعات",debit:0,credit:5000},
 {ref:"2",date:"2026-12-02",memo:"غلط",account:"الخزينة",debit:100,credit:0}]);
assert("journal grouping balanced", g.length===2&&g[0].balanced&&!g[1].balanced);
assert("excel serial date", parseDate(46023)==="2026-01-01");
assert("dmy date", parseDate("05/12/2026")==="2026-12-05");
"""
    with tempfile.NamedTemporaryFile("w",suffix=".js",delete=False,encoding="utf-8") as f:
        f.write(js); path=f.name
    r=subprocess.run(["node",path],capture_output=True,text=True)
    print(r.stdout.strip()); print(r.stderr.strip())
    if r.returncode!=0: fails.append("node logic checks")
    os.unlink(path)
else:
    print("SKIP node logic checks (node unavailable)")

print(f"\n{('ALL PASS' if not fails else str(len(fails))+' FAILURES')}")
sys.exit(1 if fails else 0)
