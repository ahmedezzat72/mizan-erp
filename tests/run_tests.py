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
check("reset sample data", "resetBtn" in html and "S=migratePhase2(seed())" in html)
check("kanban view", "kanban" in html)
check("csv export + print", "mizan-report-" in html and "window.print" in html)
check("preview.svg exists", (ROOT / "preview.svg").exists())


# --- phase 1 real-use features ---
for phrase in ["mizan-ws-registry-v1","mizan-ws-data-","loadRegistry","switchWs","emptyState",
               "الاستيراد الذكي","IMPORT_TYPES","mapColumns","parseCSV","runImport","exportExcel",
               "ExcelJS","SpreadsheetML","exportBackup","restoreFile","backupBanner","dataWarningBanner",
               "البيانات غير مضمونة بالكامل","data is not fully guaranteed",
               "الحسابات السحابية قريبا","Cloud accounts (coming soon)","Supabase",
               "ابدأ بإدخال بياناتك","payMethodSel","wsManagerHtml"]:
    check(f"phase1: {phrase}", phrase in html or phrase in readme)
check("workspace isolation keys", 'wsKey(id){return "mizan-ws-data-"+id}' in html)
check("demo migration from v1", "mizan-erp-v1" in html and "Demo | تجريبي" in html)
check("import types complete", all(k in html for k in
      ["sales:{","purchases:{","journal:{","items:{","customers:{","suppliers:{","employees:{"]))
check("export sheets complete", all(k in html for k in
      ["Summary","Trial Balance","Journal","Inventory","Cust Aging","Supp Aging","Payroll"]))
for phrase in ["migratePhase6","threeWayMatch","purchaseOrders","goodsReceipts","2060","5080","convFactor","valuationMethod","Phase 6"]:
    check(f"phase6: {phrase}", phrase in html)
check("no fake cloud login", "signInWithPassword" not in html and "supabase.createClient" not in html)


# --- phase 2 expansion: lifecycle, allocation, statements, aging=GL ---
for phrase in ["migratePhase2","docOpen","docPayStatus","allocateOldest","agingBuckets",
               "reconcileControl","buildStatement","noteLimit","postDocument","createNote",
               "شوف القيد","إشعار دائن","إشعار مدين","كشف حساب","مطابقة الأعمار مع حساب الرقابة",
               "المستند المرحل لا يحذف","للأقدم استحقاقا أولا","data-confirm","data-postdoc",
               "data-note","data-journal","allocConfirm","stmtForm","Payments دفعات وتخصيص",
               "Notes إشعارات مرتجع","Aging Recon مطابقة أعمار","Phase 2"]:
    check(f"phase2: {phrase}", phrase in html or phrase in readme)
check("no silent delete of posted (guard)", 'doc.state!=="draft"' in html)
check("draft delete only", "data-deldraft" in html and "حذف مسودة" in html)
check("backup version 20 (old restores migrate)", 'version:20' in html)
check("import creates allocations", html.count("allocations:[{docId:id,amount:paidAmt}]")==1)


# --- phase 3: bank matching, rules, close checks, lock, audit, trash ---
for phrase in ["migratePhase3","bankSignedAmount","bankBookLines","matchBankLines","ruleMatches",
               "proposeBankRule","adjustedBank","isPeriodLocked","monthCloseChecks","trashBlockers",
               "phase3Html","bindPhase3","parseBankImport","مطابقة البنك بالاستثناء","قواعد مقترحة للمراجعة فقط",
               "فحوصات إقفال الشهر","سجل التدقيق","سلة المحذوفات والعوائق","Phase 3",
               "Bank Statement كشف بنك","Audit Log سجل تدقيق","data-bankaccept","data-bankjournal",
               "bankImportApply","lockForm","unlockForm","data-trashrestore"]:
    check(f"phase3: {phrase}", phrase in html or phrase in readme)
check("rules propose only, never silent post", 'mode:"propose"' in html and "لا ترحل صامتة" in html)
check("period lock guards post()", "isPeriodLocked(S.periodLocks||[],date)" in html)
check("draft delete goes to trash", 'audit("trash",doc.id' in html)


# --- phase 4: schedules preview/approval + dimensions ---
for phrase in ["migratePhase4","scheduleInstallments","validateSchedule","parseSplit","splitAmount",
               "dimensionPL","scheduleDue","phase4Html","dimensionsHtml","bindPhase4",
               "جداول بمعاينة واعتماد","أبعاد تحليلية","مركز تكلفة","Phase 4",
               "Schedules جداول","Installments أقساط","Dimensions أبعاد","data-schedpost","schedForm","dimForm"]:
    check(f"phase4: {phrase}", phrase in html or phrase in readme)
check("approver differs from creator", "Approver must differ from creator" in html)
check("posted schedule cannot delete", "Posted installments exist; stop instead of deleting" in html)


# --- phase 5: guided setup, opening sheet, Arabic learning ---
for phrase in ["migratePhase5","openingAccounts","openingTotals","openingJournalLines","validateOpening",
               "parseOpeningPaste","setupSteps","setupProgress","BUSINESS_PRESETS","vSetup","bindPhase5",
               "إعداد موجه","أرصدة افتتاحية","دروس محاسبة بالعربي","3090","Opening أرصدة افتتاحية",
               "Setup إعداد وتعليم","data-setuptab","opcell","openingPost","openingClose","openingReverse",
               "Phase 5"]:
    check(f"phase5: {phrase}", phrase in html or phrase in readme)
check("opening correction by reversal not delete", "openingReverse" in html and "عكس قيد أرصدة افتتاحية" in html)
check("learning honest disclaimer", "مش استشارة ضريبية" in html)

# --- phase 7: multi-line documents + legacy migration ---
for phrase in ["migratePhase7","calcDocLine","docLineTotals","legacyDocLine","syncDocFromLines",
               "validateDocLines","aggregateLineStock","billMatchTotals","groupDocImportRows",
               "docLinesHtml","collectDocLines","bindDocLines","docModal","data-addline","data-dupline",
               "أسطر المستند","Sales Lines أسطر مبيعات",
               "Purchase Lines أسطر مشتريات"]:
    check(f"phase7: {phrase}", phrase in html or phrase in readme)
check("legacy totals preserved marker", "legacy:true" in html)
check("import groups same ref lines", "runDocImport" in html and "groupDocImportRows(parsed)" in html)


# --- phase 8: sales orders, delivery, invoicing policy, reservation ---
for phrase in ["migratePhase8","salesOrders","deliveryNotes","soLineProgress","soProgress","soStatus",
               "reservationPlan","availableQty","invoiceableQty","deliverySplit","phase8SalesHtml",
               "phase8InvHtml","bindPhase8","1045","بضاعة مسلمة غير مفوترة","أوامر بيع",
               "إذن تسليم","حجز مخزون","فوترة على المسلم","فوترة على المطلوب","قفل الرصيد",
               "Phase 8","Sales Orders أوامر بيع","Deliveries أذون تسليم",
               "Reservations حجوزات","data-sodeliver","data-soinvoice"]:
    check(f"phase8: {phrase}", phrase in html or phrase in readme)
check("direct invoice cannot take reserved", "كمية أكبر من المتاح غير المحجوز" in html)
check("delivery clears via 1045 not stock twice", "stockMovedQty" in html and "deliveryCostBasis" in html)


# --- phase 9: reorder planning + quotations ---
for phrase in ["migratePhase9","quotations","supplierQuotes","reorderPlan","incomingQty","demandQty",
               "quoteTotals","quoteStatus","canConvertQuote","supplierQuoteTotals","canConvertSupplierQuote",
               "compareSupplierQuotes","phase9SalesHtml","phase9PurchHtml","phase9InvHtml","bindPhase9",
               "تخطيط إعادة الطلب","عروض أسعار بيع","عروض موردين ومقارنة","التكلفة الواصلة قبل الضريبة",
               "Phase 9","Reorder Plan خطة إعادة طلب","Sales Quotes عروض بيع",
               "Supplier Quotes عروض موردين","Quote Compare مقارنة عروض",
               "data-quoteconvert","data-squoteconvert","reorderDraftBtn","preferredSupplier"]:
    check(f"phase9: {phrase}", phrase in html or phrase in readme)
check("quotes post no journal guard", "العرض لا يحجز مخزونا ولا يرحل قيدا" in html)
check("cheapest not auto selected", "الأرخص لا يختار تلقائيا" in html)


# --- phase 10: price lists + discount rules ---
for phrase in ["migratePhase10","priceLists","pricingRules","choosePriceList","itemPriceFromList",
               "pricingRuleMatches","resolvePrice","applyPricingToLines","validatePriceList",
               "validatePricingRule","pricingOverlapWarnings","phase10SalesHtml","bindPhase10",
               "pricingFields","maybePriceLines","قوائم أسعار وقواعد خصم","فاحص سعر",
               "Phase 10","Price Lists قوائم أسعار","Item Prices أسعار أصناف",
               "Pricing Rules قواعد خصم","data-pltoggle","data-prtoggle",
               "priceCheckForm","pricingRuleForm","SAMPLE10"]:
    check(f"phase10: {phrase}", phrase in html or phrase in readme)
check("old docs not silently repriced", "المستندات القديمة لا يعاد تسعيرها صامتا" in html)
check("checker explains trace", "trace.join" in html)


# --- phase 11: returns/RMA + credit limits/holds ---
for phrase in ["migratePhase11","creditLimitFor","customerExposure","creditCheck","validateCreditSettings",
               "returnableQty","returnTotals","validateReturn","canTransitionReturn","settlementPlan",
               "phase11SalesHtml","bindPhase11","creditGate","creditCheckForm","creditSettingsForm",
               "custCreditForm","returnForm","مرتجعات وحدود ائتمان","حجز ائتماني","رسوم إعادة تخزين",
               "Phase 11","Returns مرتجعات","Credit Limits حدود ائتمان",
               "data-rmaapprove","data-rmasettle","1046","5090","RMA-1"]:
    check(f"phase11: {phrase}", phrase in html or phrase in readme)
check("return posts nothing before settlement guard", "لا يرحل قيدا ولا يحرك مخزونا قبل الاعتماد والاستلام والفحص" in html)
check("approver differs from responsible", "المعتمد لازم يختلف عن مسؤول المتابعة" in html)
check("hold allows drafts wording", "الحجز يحجب الاعتماد والترحيل ويسمح بالمسودة" in html)

# --- phase 12: payment terms, installments, reminders, purchase returns ---
for phrase in ["migratePhase12","defaultPaymentTerms","validatePaymentTerm","termDueDate","buildInstallments",
               "installmentStatus","earlyDiscountPlan","reminderQueue","parseTermLines","purchaseReturnable",
               "purchaseReturnTotals","validatePurchaseReturn","canTransitionPurchaseReturn",
               "phase12SalesHtml","phase12PurchHtml","bindPhase12","paymentTermForm","termCheckForm",
               "reminderSettingsForm","purchaseReturnForm","custTermForm","supTermForm",
               "شروط سداد وأقساط وتذكيرات","مرتجعات مشتريات","خصم تعجيل","طابور تذكير التحصيل",
               "Phase 12","Payment Terms شروط سداد","Doc Installments أقساط مستندات",
               "Reminders تذكيرات","Purchase Returns مرتجعات مشتريات","reminderLog",
               "data-pttoggle","data-remlog","data-rempromise","data-earlydisc",
               "data-pretapprove","data-pretsettle","4040","5100","PT-3070","PT-EARLY"]:
    check(f"phase12: {phrase}", phrase in html or phrase in readme)
check("reminder sends nothing itself wording", "لا يبعت بريد او واتساب بنفسه" in html)
check("purchase return separates stock and liability", "يفصل خروج البضاعة عن تخفيض التزام المورد" in html)
check("grir purchase return path plain wording",
      "قفل حساب بضاعة مستلمة لم تفوتر" in html)
check("pct sum 100 guard", "pctSum100" in html)



# --- phase 13: fixed assets register, depreciation runs, disposal, transfers ---
for phrase in ["migratePhase13","fixedAssets","depreciationRuns","assetSettings","assetNbv",
               "assetStatus","validateAsset","assetMonthlyCharge","depreciationPreview",
               "validateDepreciationRun","acquisitionLines","disposalPlan","assetRegisterTotals",
               "assetForecast","fullyDepreciatedInUse","disposalRows","phase13Html","bindPhase13",
               "assetForm","deprRunForm","disposalForm","transferForm","assetPolicyForm",
               "أصول ثابتة","تشغيل إهلاك","استبعاد أصل","أمين عهدة","صافي القيمة الدفترية",
               "Phase 13","Fixed Assets أصول ثابتة","Depreciation Runs إهلاك",
               "Disposals استبعادات","data-deprreverse","4050","5110","FA-001"]:
    check(f"phase13: {phrase}", phrase in html or phrase in readme)
check("opening asset no journal labelled", "أصل افتتاحي بدون قيد" in html)
check("duplicate run blocked wording", "نفس الشهر لا يتشغل مرتين" in html)
check("approver differs from preparer wording", "معتمد مختلف عن المعد" in html)
check("transfer no journal wording", "بدون قيد" in html and "سجل حركة الأصول" in html)
check("register vs ledger check", "مطابقة السجل مع الأستاذ" in html)
check("empty workspace assets empty", "fixedAssets:[],depreciationRuns:[]" in html)

# --- phase 14: budget vs actual by account and branch ---
for phrase in ["migratePhase14","budgets","budgetSettings","budgetAccounts","validateBudgetLine",
               "upsertBudget","removeBudget","budgetForMonth","budgetActual","budgetVariance",
               "budgetAlert","budgetRows","budgetTotals","budgetYtd","fillBudgetYear",
               "copyBudgetMonth","budgetSheetRows","BUDGET_EXPORT_HEAD","vBudget","bindPhase14",
               "budgetForm","budgetBulkForm","budgetCopyForm","budgetSettingsForm","budgetMonthInput",
               "data-budgetedit","data-budgetdel","budgetXlsxBtn","الموازنة والفعلي","كل الفروع مجمعة",
               "تنبيهات الفرق","من أول السنة وتوقع نهاية السنة","تعبئة جماعية","نسخ شهر لشهر تاني",
               "Phase 14","Budget vs Actual موازنة وفعلي","version 14","budPlan"]:
    check(f"phase14: {phrase}", phrase in html or phrase in readme)
check("budget module in launcher/sidebar/views", '["budget","🎯"' in html and "budget:vBudget" in html
      and "budget:" in html)
check("empty workspace budgets empty", "budgets:[],budgetSettings:{alertPct:10}" in html)
check("seed SAMPLE budgets", "budMonths" in html and "2027-10" in html)
check("budget sheet name fits Excel 31", len("Budget vs Actual موازنة وفعلي") <= 31)
_p14ui = re.search(r"Phase 14: budget vs actual(.*?)function audit\(action", html, re.S)
_p14pure = re.search(r"Phase 14 pure logic(.*?)//PURE-END", html, re.S)
_p14readme = re.search(r"## Phase 14 expansion(.*?)## Phase 13 expansion", readme, re.S)
check("phase14 sections found", bool(_p14ui and _p14pure and _p14readme))
if _p14ui and _p14pure and _p14readme:
    _p14all = _p14ui.group(1) + _p14pure.group(1) + _p14readme.group(1)
    check("phase14 arabic has no shadda", chr(0x651) not in _p14all)
    check("phase14 no salary/place/hours claims",
          all(x not in _p14all for x in ["Shebin", "salary", "5 hours", "شبين"]))


# --- phase 15: recurring journal templates + approval workflow ---
for phrase in ["migratePhase15","recurringTemplates","recurringDrafts","recurringGeneratedKeys",
               "recurringTotals","validateRecurringTemplate","recurringDue","recurringKey",
               "generateRecurringDrafts","approveRecurringDraft","rejectRecurringDraft",
               "canPostRecurringDraft","markRecurringPosted","recurringSheetRows",
               "RECURRING_EXPORT_HEAD","vRecurring","bindPhase15","recurringForm",
               "recurringGenForm","recurringAddLine","recurringXlsxBtn","data-rtapprove",
               "data-rtreject","data-rtpost","data-rtedit","data-rtdel","data-rttoggle",
               "قيود متكررة واعتماد","Phase 15","Recurring قيود متكررة",
               "recurringTemplateCreate","recurringTemplateEdit",
               "recurringTemplateDelete","recurringGenerate","recurringApprove",
               "recurringReject","recurringPost","RT-1","RT-2","استحقاق إيجار شهري SAMPLE",
               "اطفاء تأمين ربع سنوي SAMPLE"]:
    check(f"phase15: {phrase}", phrase in html or phrase in readme)
check("recurring module in launcher/sidebar/views", '["recurring","🔁"' in html
      and "recurring:vRecurring" in html and "bindPhase15()" in html)
check("empty workspace recurring empty",
      "recurringTemplates:[],recurringDrafts:[],recurringGeneratedKeys:[]" in html)
check("recurring sheet name fits Excel 31", len("Recurring قيود متكررة") <= 31)
check("duplicate generation wording", "لا يتولد مرتين" in html)
check("approver differs wording phase15", "باسم مختلف عن المعد" in html)
check("quarterly cycle documented", "كل 3 شهور من شهر البداية" in html
      and "every 3 months counted from that same start month" in readme)
_p15ui = re.search(r"Phase 15: recurring journal templates(.*?)function docList", html, re.S)
_p15pure = re.search(r"Phase 15 pure logic(.*?)//PURE-END", html, re.S)
_p15readme = re.search(r"## Phase 15 expansion(.*?)## Phase 14 expansion", readme, re.S)
check("phase15 sections found", bool(_p15ui and _p15pure and _p15readme))
if _p15ui and _p15pure and _p15readme:
    _p15all = _p15ui.group(1) + _p15pure.group(1) + _p15readme.group(1)
    check("phase15 arabic has no shadda", chr(0x651) not in _p15all)
    check("phase15 no salary/place/hours claims",
          all(x not in _p15all for x in ["Shebin", "salary", "5 hours", "شبين"]))



# --- phase 16: multi-currency, user-entered rates, settlement, revaluation ---
for phrase in ["migratePhase16","defaultCurrencies","validateCurrency","validateFxRate",
               "latestFxRate","fxConvertLines","fxDocTotals","docCurrency","isForeignDoc",
               "docTotalFx","docOpenFx","fxSettlementPlan","applyFxSettlement",
               "fxRevaluationPreview","validateFxRevaluation","applyFxRevaluation",
               "fxExposure","fxSheetRows","FX_EXPORT_HEAD","vFx","bindPhase16",
               "fxCurrencyForm","fxRateForm","fxSettleForm","fxRevalPreviewForm",
               "fxRevalPostForm","fxXlsxBtn","data-fxtoggle","data-fxedit","data-fxratedel",
               "fxDocFields","fxDocBadge","عملات أجنبية وفروق عملة","Phase 16",
               "FX عملات أجنبية","fxCurrencyCreate","fxRateCreate",
               "fxSettlement","fxRevaluation","INV-1003","BILL-502",
               "SAMPLE fictional rate, not live","4030","5090","fxRevalAdj"]:
    check(f"phase16: {phrase}", phrase in html or phrase in readme)
check("fx module in launcher/sidebar/views", '["fx","💱"' in html
      and "fx:vFx" in html and "bindPhase16()" in html)
check("empty workspace fx preset currencies no rates",
      "currencies:defaultCurrencies(),fxRates:[],fxRevaluations:[]" in html)
check("fx sheet name fits Excel 31", len("FX عملات أجنبية") <= 31)
check("no live feed wording", "لا توجد تغذية أسعار مباشرة" in html
      and "no live rate feed" in readme)
check("user enters rates wording", "كل سعر صرف يدخله المستخدم بنفسه" in html)
check("seed sample rates labelled", html.count("SAMPLE fictional rate, not live") == 2)
check("seed foreign docs egp totals unchanged",
      'total:72000,paid:0,item:"i1",qty:90,currency:"USD",fxRate:48,totalFx:1500' in html
      and 'total:34000,paid:0,currency:"EUR",fxRate:34,totalFx:1000' in html)
check("duplicate revaluation wording", "لا يعاد تقييمهما مرتين" in html)
check("approver differs wording phase16", "مختلف عن المعد" in html)
check("settlement gain loss accounts wording",
      "مكسب فروق عملة 4030" in html and "خسارة 5090" in html)
_p16ui = re.search(r"Phase 16: multi-currency(.*?)function docList", html, re.S)
_p16pure = re.search(r"Phase 16 pure logic(.*?)//PURE-END", html, re.S)
_p16readme = re.search(r"## Phase 16 expansion(.*?)## Phase 15 expansion", readme, re.S)
check("phase16 sections found", bool(_p16ui and _p16pure and _p16readme))
if _p16ui and _p16pure and _p16readme:
    _p16all = _p16ui.group(1) + _p16pure.group(1) + _p16readme.group(1)
    check("phase16 arabic has no shadda", chr(0x651) not in _p16all)
    check("phase16 no salary/place/hours claims",
          all(x not in _p16all for x in ["Shebin", "salary", "5 hours", "شبين"]))


# --- phase 17: cost center / project / channel reporting + dimension budgets ---
for phrase in ["migratePhase17","dimensionPLReport","dimensionPLYtd","dimTopExpenses",
               "validateDimBudget","upsertDimBudget","removeDimBudget","dimBudgetRows",
               "dimPLSheetRows","dimBudgetSheetRows","DIM_PL_EXPORT_HEAD",
               "DIM_BUDGET_EXPORT_HEAD","phase17Html","bindPhase17","dimBudgetForm",
               "data-dimbudgetedit","data-dimbudgetdel","dimXlsxBtn","dimBudgets",
               "Dimension P&L أبعاد مفصلة","Dimension Budget موازنة أبعاد",
               "Phase 17","version:17","dimBudgetCreate","dimBudgetEdit",
               "dimBudgetDelete","موازنة الأبعاد والفعلي","أكبر مصروفات كل قيمة",
               "قائمة دخل مفصلة","DBUD-"]:
    check(f"phase17: {phrase}", phrase in html or phrase in readme)
check("empty workspace dim budgets empty", "dimBudgets:[],phase12:true" in html
      and "phase17:true" in html)
check("seed SAMPLE dim budgets dec 2026", '"costCenter","cc1",0,240000' in html
      and '"project","pr1",460000,380000' in html and '"channel","ch3",110000,80000' in html)
check("dim sheets fit Excel 31", len("Dimension P&L أبعاد مفصلة") <= 31
      and len("Dimension Budget موازنة أبعاد") <= 31)
check("dim budget no double count wording", "لا تتجمع مع موازنة الحسابات" in html
      and "never added to account budgets" in readme)
check("export both paths share sheets", "exportSheets(only)" in html
      and "ExcelJS" in html and "SpreadsheetML fallback" in html
      and html.count("Dimension P&L أبعاد مفصلة") == 1
      and html.count("Dimension Budget موازنة أبعاد") == 1)
_p17ui = re.search(r"Phase 17: cost center(.*?)function render\(\)", html, re.S)
_p17pure = re.search(r"Phase 17 pure logic(.*?)//PURE-END", html, re.S)
_p17readme = re.search(r"## Phase 17 expansion(.*?)## Phase 16 expansion", readme, re.S)
check("phase17 sections found", bool(_p17ui and _p17pure and _p17readme))
if _p17ui and _p17pure and _p17readme:
    _p17all = _p17ui.group(1) + _p17pure.group(1) + _p17readme.group(1)
    check("phase17 arabic has no shadda", chr(0x651) not in _p17all)
    check("phase17 no salary/place/hours claims",
          all(x not in _p17all for x in ["Shebin", "salary", "5 hours", "شبين"]))
check("hero has no phase jargon", "المرحلة 19" not in html and "نظام أصلي متكامل" in html)


# --- phase 18: dim budget YTD/forecast, copy/bulk, saved views, print pack ---
for phrase in ["migratePhase18","dimBudgetYtd","fillDimBudgetYear","copyDimBudgetMonth",
               "dimJournalForBranch","cleanDimReportView","validateDimReportView",
               "upsertDimReportView","removeDimReportView","applyDimReportView",
               "dimPrintPackData","dimPrintPackHtml","dimBudgetYtdSheetRows",
               "dimReportViewSheetRows","DIM_BUDGET_YTD_EXPORT_HEAD",
               "DIM_VIEWS_EXPORT_HEAD","dimReportViews","dimCurrentView",
               "dimViewSaveForm","dimBudgetBulkForm","dimBudgetCopyForm",
               "dimPrintPackBtn","dimPrintPack","printing-dim-pack",
               "data-dimviewapply","data-dimviewdel","dimViewKindSel",
               "dimViewModeSel","dimViewMonthInput","dimViewBranchSel",
               "dimViewThresholdInput","dimViewReset","dimViewSave","dimViewApply",
               "dimViewDelete","dimBudgetBulk","dimBudgetCopy","DVIEW-",
               "Dimension YTD موازنة أبعاد سنة","Dimension Views عروض أبعاد",
               "Phase 18","version 18","حزمة طباعة الأبعاد",
               "عروض أبعاد محفوظة","موازنة الأبعاد من أول السنة"]:
    check(f"phase18: {phrase}", phrase in html or phrase in readme)
check("empty workspace dim views empty",
      "phase18:true,dimReportViews:[],dimCurrentView:null" in html
      and "dimView:1,jdraft:1},lastBackup" in html)
check("seed SAMPLE saved views labelled",
      "مراكز تكلفة من أول السنة SAMPLE" in html
      and "قنوات شهرية SAMPLE" in html and "dimView:3" in html)
check("seed dim budgets span budMonths",
      "budMonths.forEach(m=>S.dimBudgets.push(" in html)
check("dim ytd/views sheets fit Excel 31",
      len("Dimension YTD موازنة أبعاد سنة") <= 31
      and len("Dimension Views عروض أبعاد") <= 31)
check("export dim sheets once each, shared paths",
      html.count("Dimension YTD موازنة أبعاد سنة") == 1
      and html.count("Dimension Views عروض أبعاد") == 1
      and "exportSheets(only)" in html)
check("dim sheets no misleading grand total", "noTotal:true" in html
      and "!sh.noTotal" in html)
check("per-kind totals wording, no cross-kind sum",
      "الإجماليات لكل بعد لوحده" in html
      and "Totals are shown per dimension kind only" in readme)
check("branch filter honesty wording",
      "ليست مقسمة بالفرع الا بعد الفرع نفسه" in html
      and "not split by branch except for the branch dimension" in readme)
check("print pack css hides rest", "body.printing-dim-pack" in html
      and "#dimPrintPack{display:none}" in html)
check("hero english clean", "Phase 19 —" not in html and "original integrated system" in html)
_p18ui = re.search(r"Phase 18 pure logic(.*?)//PURE-END", html, re.S)
_p18readme = re.search(r"## Phase 18 expansion(.*?)## Phase 17 expansion", readme, re.S)
check("phase18 sections found", bool(_p18ui and _p18readme))
if _p18ui and _p18readme:
    _p18all = _p18ui.group(1) + _p18readme.group(1)
    check("phase18 arabic has no shadda", chr(0x651) not in _p18all)
    check("phase18 no salary/place/hours claims",
          all(x not in _p18all for x in ["Shebin", "salary", "5 hours", "شبين"]))

# --- phase 19: drill-down, annual phasing, plain wording/dates, round trip ---
for phrase in ["migratePhase19","dimDrilldown","cleanDimDrill","dimLineValueId",
               "phaseSplit","applyAccountPhasing","applyDimPhasing",
               "accountPhaseExisting","dimPhaseExisting","dimDrillSheetRows",
               "budgetPhasingSheetRows","DIM_DRILL_EXPORT_HEAD",
               "BUDGET_PHASE_EXPORT_HEAD","dimDrillPanelHtml","dimDrillBtn",
               "accountPhaseCardHtml","dimPhaseFormHtml","bindPhase19",
               "data-dimdrill","dimDrillClear","accPhaseForm","accPhaseApply",
               "dimPhaseForm","dimPhaseApply","budgetPhasing","dimBudgetPhasing",
               "Dimension Drill تفاصيل أبعاد","Budget Spread توزيع موازنة",
               "Phase 19","version:19","أسطر القيود وراء الرقم",
               "توزيع موازنة السنة على الشهور","معاينة قبل التطبيق",
               "fmtDate","fmtMonth","displayDates","excelDateCell","csvCell",
               "splitHeaderRows","validYmd","dd/mm/yyyy","#,##0.00",
               "27/12/2026","يوم/شهر/سنة","كود الصنف","الكمية الموجودة",
               "أقل كمية للتنبيه","كمية الجرد الفعلي","الوارد أولا يصرف أولا",
               "بضاعة مستلمة ولم تصل فاتورتها بعد","قناة بيع",
               "المبلغ قبل الضريبة","تاريخ الاستحقاق"]:
    check(f"phase19: {phrase}", phrase in html or phrase in readme)
check("empty workspace drill empty phase19",
      "dimCurrentView:null,phase19:true,dimDrill:null" in html)
check("drill/phasing sheets fit Excel 31",
      len("Dimension Drill تفاصيل أبعاد") <= 31
      and len("Budget Spread توزيع موازنة") <= 31)
check("export drill/phasing sheets once each, shared paths",
      html.count("Dimension Drill تفاصيل أبعاد") == 1
      and html.count("Budget Spread توزيع موازنة") == 1
      and "exportSheets(only)" in html
      and "ss:Type=\"DateTime\"" in html)
check("smart import reads raw excel cells",
      html.count("sheet_to_json(ws,{header:1,raw:true") == 2)
check("render shows plain dates", "displayDates(dataWarningBanner()" in html
      and "fmtMonth(m)" in html)
check("inventory heads not mixed abbreviations",
      "الحد الأدنى / Min" not in html and 'tbl([["SKU"]' not in html)
check("no visible phase headings", "المرحلة 6 —" not in html and "Phase 6 —" not in html)
_p19ui = re.search(r"Phase 19: dimension drill-down(.*?)function phase17Html",
                   html, re.S)
_p19pure = re.search(r"Phase 19 pure logic(.*?)//PURE-END", html, re.S)
_p19readme = re.search(r"## Phase 19 expansion(.*?)## Phase 18 expansion",
                       readme, re.S)
check("phase19 sections found", bool(_p19ui and _p19pure and _p19readme))
if _p19ui and _p19pure and _p19readme:
    _p19all = _p19ui.group(1) + _p19pure.group(1) + _p19readme.group(1)
    check("phase19 arabic has no shadda", chr(0x651) not in _p19all)
    check("phase19 no salary/place/hours claims",
          all(x not in _p19all for x in ["Shebin", "salary", "5 hours", "شبين"]))

# --- phase 20: journal correction, reversal, posting controls ---
for phrase in ["migratePhase20","phase20JournalHtml","bindPhase20",
               "validateJournalDraft","canReverseJournal","reversalLines",
               "findDuplicateJournal","verifyJournalChain","stampJournalChain",
               "journalControlSheetRows","JOURNAL_CONTROL_EXPORT_HEAD",
               "Journal Control رقابة قيود","journalDrafts","postingControls",
               "data-jereverse","data-jecorrect","data-jecopy","data-jdapprove",
               "data-jdreject","data-jdpost","jeControlsForm","jeFilterStatus",
               "Phase 20","version:20","تصحيح القيود وعكسها وضوابط الترحيل",
               "قيد يدوي جديد متعدد الأسطر","بانتظار اعتماد",
               "عكس مجدول","سلسلة بصمة التحقق","يتصحح من مستنده",
               "تسوية مصروف مستحق SAMPLE","تأمين مقدم سنوي SAMPLE",
               "journalfix","تصحيح قيد مرحل"]:
    check(f"phase20: {phrase}", phrase in html or phrase in readme)
check("empty workspace journal drafts empty phase20",
      "phase20:true,journalDrafts:[],postingControls:" in html
      and "jdraft:1}" in html)
check("journal control sheet fits Excel 31",
      len("Journal Control رقابة قيود") <= 31)
check("export journal control sheet once, shared paths",
      html.count("Journal Control رقابة قيود") == 1
      and "exportSheets(only)" in html)
check("posted journal never edited guard in wording",
      "القيد المرحل لا يتعدل ولا يتمسح" in html)
_p20ui = re.search(r"Phase 20: journal correction(.*?)function vSales",
                   html, re.S)
_p20pure = re.search(r"Phase 20 pure logic(.*?)//PURE-END", html, re.S)
_p20readme = re.search(r"## Phase 20 expansion(.*?)## Phase 19 expansion",
                       readme, re.S)
check("phase20 sections found", bool(_p20ui and _p20pure and _p20readme))
if _p20ui and _p20pure and _p20readme:
    _p20all = _p20ui.group(1) + _p20pure.group(1) + _p20readme.group(1)
    check("phase20 arabic has no shadda", chr(0x651) not in _p20all)
    check("phase20 no salary/place/hours claims",
          all(x not in _p20all for x in ["Shebin", "5 hours", "شبين"]))
    check("phase20 no copied-system claim",
          "no experience with those systems is claimed" in _p20readme.group(1))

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
const inv=(id,due,total,paid,ret,state)=>({id,date:"2026-12-01",due,total,paid:paid||0,returned:ret||0,state:state||"posted"});
assert("draft open zero", docOpen(inv("A","2026-12-10",1000,0,0,"draft"))===0);
assert("draft status", docPayStatus(inv("A","2026-12-10",1000,0,0,"draft"))==="draft");
assert("confirmed status", docPayStatus(inv("A","2026-12-10",1000,0,0,"confirmed"))==="confirmed");
assert("unpaid status", docPayStatus(inv("A","2026-12-10",1000))==="unpaid");
assert("partial status", docPayStatus(inv("A","2026-12-10",1000,400))==="partial");
assert("paid status", docPayStatus(inv("A","2026-12-10",1000,1000))==="paid");
assert("returned status", docPayStatus(inv("A","2026-12-10",1000,0,1000))==="returned");
assert("open after return", docOpen(inv("A","2026-12-10",1000,200,300))===500);
const docs=[inv("NEW","2027-01-20",500),inv("OLD","2026-12-05",700,200),inv("MID","2026-12-25",400)];
const al=allocateOldest(docs,900);
assert("oldest first allocation", al.allocations[0].docId==="OLD"&&al.allocations[0].amount===500&&al.allocations[1].docId==="MID"&&al.allocations[1].amount===400);
assert("allocation unallocated excess", allocateOldest(docs,2000).unallocated===600);
assert("allocation exact", allocateOldest(docs,1400).unallocated===0);
const bk=agingBuckets([inv("A","2027-01-10",100),inv("B","2026-12-20",200),inv("C","2026-11-20",300),inv("D","2026-09-01",400),inv("E","2026-09-01",999,999)],"2026-12-27");
assert("aging buckets", bk[0]===100&&bk[1]===200&&bk[2]===300&&bk[3]===400);
const rc=reconcileControl(1000,850,100,50);
assert("aging=GL zero check", rc.expected===850&&rc.residual===0&&rc.zero);
const rc2=reconcileControl(1000,900,100,50);
assert("aging residual flagged", rc2.residual===50&&!rc2.zero);
const st=buildStatement(
 [{id:"INV-1",date:"2026-11-05",total:1000,journalIds:["JE-1"]},{id:"INV-2",date:"2026-12-10",total:500,journalIds:["JE-2"]}],
 [{id:"PAY-1",date:"2026-12-15",amount:700,unallocated:200,journalId:"JE-3"}],
 [{id:"CN-1",date:"2026-12-20",type:"credit",amount:100,reason:"مرتجع",journalId:"JE-4"}],
 "2026-12-01","2026-12-31");
assert("statement opening", st.opening===1000);
assert("statement rows+running", st.rows.length===3&&st.rows[0].running===1500&&st.rows[1].running===800&&st.closing===700);
assert("note limit", noteLimit(inv("A","2026-12-10",1000,800,250))===750);


const stmt=[{id:"BS1",date:"2026-12-20",desc:"تحصيل",ref:"JE-9",amount:5000,status:"exception"},
 {id:"BS2",date:"2026-12-22",desc:"إيجار",ref:"",amount:-2000,status:"exception"},
 {id:"BS3",date:"2026-12-27",desc:"مصاريف",ref:"CHG",amount:-450,status:"exception"},
 {id:"BS4",date:"2026-12-27",desc:"مبلغ فقط",ref:"",amount:777,status:"exception"}];
const book=[{journalId:"JE-9",date:"2026-12-20",ref:"JE-9",amount:5000},
 {journalId:"JE-10",date:"2026-12-21",ref:"JE-10",amount:-2000},
 {journalId:"JE-11",date:"2026-11-01",ref:"JE-11",amount:777}];
const props=matchBankLines(stmt,book,7);
assert("bank exact ref proposal", props[0].kind==="exactRef"&&props[0].journalId==="JE-9");
assert("bank amount+date proposal", props[1].kind==="amountDate"&&props[1].journalId==="JE-10");
assert("bank amount-only flagged", props[2].kind==="amountOnly");
assert("bank unmatched exception stays", props.length===3);
assert("signed deposit/withdrawal", bankSignedAmount(1000,250,"")===750&&bankSignedAmount("","",-450)===-450);
const rules=[{id:"R1",name:"charges",direction:"out",field:"desc",op:"contains",value:"مصاريف",account:"5060",amountLimit:1000,active:true,mode:"propose"}];
assert("rule proposes charges", proposeBankRule(stmt[2],rules).account==="5060");
assert("rule amount limit blocks", !ruleMatches(rules[0],{date:"2026-12-27",desc:"مصاريف كبيرة",ref:"",amount:-5000}));
assert("rule direction blocks deposit", !ruleMatches(rules[0],{desc:"مصاريف",ref:"",amount:450}));
const adj=adjustedBank(100000,100750,[],[{amount:-450},{amount:1200}]);
assert("adjusted balances zero", adj.adjustedBook===100750&&adj.adjustedStatement===100750&&adj.diff===0&&adj.zero);
const adj2=adjustedBank(100000,99000,[{amount:3000}],[]);
assert("adjusted statement with transit", adj2.adjustedStatement===102000&&adj2.diff===-2000&&!adj2.zero);
assert("period locked check", isPeriodLocked([{month:"2026-12",active:true}],"2026-12-15")&&!isPeriodLocked([{month:"2026-12",active:false}],"2026-12-15"));
const cc=monthCloseChecks({month:"2026-12",journal:[{date:"2026-12-01",lines:[{debit:100,credit:90}]}],
 invoices:[inv("D1","2026-12-10",500,0,0,"draft")],bills:[],bankStatements:stmt,items:[{qty:-1}],
 payments:[{date:"2026-12-05",unallocated:200}],periodLocks:[],agingResidualCustomer:50,agingResidualSupplier:0});
assert("close checks flag all", cc.filter(c=>!c.ok).length===7&&cc.find(c=>c.key==="bank").count===4);
assert("trash blockers posted+note+lock", trashBlockers({id:"INV-1",state:"posted",date:"2026-12-01"},
 [{docId:"INV-1"}],[],[{month:"2026-12",active:true}]).join(",")==="postedUseNote,linkedNote,periodLocked");
assert("trash draft clean", trashBlockers({id:"INV-2",state:"draft",date:"2026-12-01"},[],[],[]).length===0);

const sch={type:"prepaid",name:"rent",total:60000,start:"2027-01-31",count:12,freqMonths:1,basis:"months",debitAcc:"5030",creditAcc:"1060",posted:{}};
const ins=scheduleInstallments(sch);
assert("schedule equal months", ins.length===12&&ins[0].amount===5000&&ins.reduce((s,x)=>s+x.amount,0)===60000);
assert("schedule month-end dates", ins[0].date==="2027-01-31"&&ins[1].date==="2027-02-28"&&ins[2].date==="2027-03-31");
const dep=scheduleInstallments({type:"depreciation",total:180000,salvage:18000,start:"2027-01-31",count:60,freqMonths:1,basis:"months"});
assert("depreciation salvage", dep[0].amount===2700&&dep.reduce((s,x)=>s+x.amount,0)===162000);
const days=scheduleInstallments({type:"deferred",total:36500,start:"2027-01-31",count:12,freqMonths:1,basis:"days"});
assert("days basis sums exact", Math.abs(days.reduce((s,x)=>s+x.amount,0)-36500)<0.01&&days[1].amount<days[0].amount);
const round=scheduleInstallments({type:"recurring",total:100,start:"2027-01-15",count:3,freqMonths:1,basis:"months"});
assert("rounding last absorbs", round[0].amount===33.33&&round[2].amount===33.34);
assert("validate schedule ok", validateSchedule(sch).length===0);
assert("validate split blocks", validateSchedule({...sch,splitText:"Ops:60,Admin:30"}).includes("split"));
assert("split exact piastre", splitAmount(100.01,"تشغيل:60, إدارة:40").diff===0);
assert("split sum100 guard", parseSplit("A:60,B:30").error==="sum100");
const dj=[{date:"2026-12-10",branch:"b1",lines:[{acc:"4010",debit:0,credit:1000,dims:{channel:"ch1",project:"pr1",costCenter:"cc1"}},{acc:"5030",debit:400,credit:0,dims:{channel:"ch1",costCenter:"cc1"}},{acc:"5060",debit:100,credit:0,dims:{}}]}];
const dacc=[{code:"4010",type:"income"},{code:"5030",type:"expense"},{code:"5060",type:"expense"}];
const dpl=dimensionPL(dj,dacc,"channel","2026-12",[{id:"b1",name:"Main"}],{channels:[{id:"ch1",name:"Retail"}],projects:[],costCenters:[]});
assert("dimension PL untagged visible", dpl.find(r=>r.label==="Retail").net===600&&dpl.find(r=>r.id==="").net===-100);
assert("dimension PL reconciles", dpl.reduce((s,r)=>s+r.net,0)===500);
assert("schedule due only unposted active", scheduleDue([{...sch,posted:{0:"JE-1"}},{...sch,id:"S2",status:"stopped"}],"2027-03-01").length===1);

const opLines={"1010":{debit:10000,credit:0},"1040":{debit:20000,credit:0},"2010":{debit:0,credit:5000}};
assert("opening totals diff", openingTotals(opLines).diff===25000);
const oj=openingJournalLines(opLines);
assert("opening clearing line", oj.some(l=>l[0]==="3090"&&l[2]===25000));
assert("opening journal balanced", oj.reduce((s,l)=>s+l[1],0)===oj.reduce((s,l)=>s+l[2],0));
assert("opening both sides blocked", validateOpening({"1010":{debit:5,credit:5}},"2026-12-31").length>0);
assert("opening empty blocked", validateOpening({},"2026-12-31").includes("empty"));
assert("day before go-live", dayBefore("2027-01-01")==="2026-12-31");
const paste=parseOpeningPaste("1010\\t7000\\t\\n2010\\t\\t2000\\n9999\\t5\\t",[{code:"1010",name:"Cash"},{code:"2010",name:"Suppliers"}]);
assert("paste applied + numbered error", paste.applied===2&&paste.errors[0].row===3);
const prog=setupProgress({company:"x",currency:"EGP",branches:[{name:"Main"}],customers:[{}],suppliers:[],items:[],employees:[],invoices:[],bills:[],bankStatements:[],journal:[],lastBackup:"",setup:{manualChecks:{},opening:{status:"draft"}}});
assert("setup progress computed", prog.done===3&&prog.total===12);
const po6={id:"PO-T",qty:10,purchaseUnit:"box",convFactor:20,unitPrice:1700,status:"confirmed"};
const gr6=[{poId:"PO-T",status:"posted",accepted:9,rejected:1,convFactor:20,acceptedStockQty:180}];
const bill6=[{poId:"PO-T",state:"posted",qty:9,convFactor:20,stockQty:180,net:15300,discount:0}];
const m6=threeWayMatch(po6,gr6,bill6,{priceTolPct:2,priceTolAmt:500,qtyTol:0});
assert("three-way matched converted", m6.ordered===200&&m6.received===180&&m6.rejected===20&&m6.billed===180&&m6.status==="matched"&&m6.grir===0&&m6.suggestedPayable===15300);
const mOver=threeWayMatch(po6,gr6,[{poId:"PO-T",state:"posted",stockQty:200,net:17000}],{priceTolPct:2,priceTolAmt:500,qtyTol:0});
assert("over-billed held", mOver.status==="overBilled"&&mOver.held&&mOver.suggestedPayable===0);
const mPrice=threeWayMatch(po6,gr6,[{poId:"PO-T",state:"posted",stockQty:180,net:18000}],{priceTolPct:2,priceTolAmt:500,qtyTol:0});
assert("price variance smaller tolerance held", mPrice.status==="priceVariance"&&mPrice.tolerance===306&&mPrice.held);
assert("unit conversion", stockQtyOf(10,20)===200&&stockPriceOf(1700,20)===85);
const fifo={qty:0,cost:0,avgRate:0,valuationMethod:"fifo",layers:[]};
addStock(fifo,10,100,"2026-12-01","GRN-A");addStock(fifo,10,120,"2026-12-02","GRN-B");
const fifoOut=consumeStock(fifo,15);
assert("FIFO consumes oldest", fifoOut.amount===1600&&fifo.qty===5&&layerValue(fifo)===600&&layerQty(fifo)===5);
const mov={qty:0,cost:0,avgRate:0,valuationMethod:"moving",layers:[]};
addStock(mov,10,100,"2026-12-01","GRN-A");addStock(mov,10,120,"2026-12-02","GRN-B");
assert("moving average receipt", mov.avgRate===110&&itemValue(mov)===2200);
const movOut=consumeStock(mov,15);
assert("moving average issue", movOut.amount===1650&&mov.qty===5&&mov.avgRate===110&&itemValue(mov)===550);

const ml=docLineTotals([
 {item:"i1",description:"A",qty:10,price:150,discount:100,taxRate:14,account:"4010"},
 {item:"",description:"Service",qty:2,price:500,discountPct:10,taxRate:0,account:"4020"}]);
assert("multi-line totals piastre", ml.net===2500&&ml.discount===200&&ml.tax===196&&ml.total===2496);
assert("multi-line qty stock", ml.qty===12&&ml.stockQty===10);
const legacy={id:"INV-OLD",total:48500,paid:48500,item:"i1",qty:120};
syncDocFromLines(legacy,"customer");
assert("legacy single-line migration total preserved", legacy.lines.length===1&&legacy.total===48500&&legacy.net===48500&&legacy.tax===0&&legacy.lines[0].legacy);
const legacyTax={id:"BILL-OLD",total:22800,net:20000,discount:0,tax:2800,item:"i1",qty:50,convFactor:20,stockQty:1000};
syncDocFromLines(legacyTax,"supplier");
assert("legacy tax preserved exact", legacyTax.total===22800&&legacyTax.tax===2800&&legacyTax.stockQty===1000);
const migrated7=migratePhase7({invoices:[{id:"I1",total:100,item:"i1",qty:1}],bills:[{id:"B1",total:200}]});
assert("phase7 migration both docs", migrated7.phase7&&migrated7.invoices[0].lines.length===1&&migrated7.bills[0].lines.length===1&&migrated7.bills[0].total===200);
assert("validate lines blocks discount over net", validateDocLines([{item:"i1",qty:1,price:100,discount:150,taxRate:14}]).includes("line1:discount"));
assert("validate service needs description", validateDocLines([{item:"",description:"",qty:1,price:100}]).includes("line1:description"));
assert("aggregate stock same item", aggregateLineStock([{item:"i1",qty:2,stockQty:40},{item:"i1",qty:1,stockQty:20},{item:"i2",qty:3}]).i1===60);
const multiBill={poId:"PO-T",state:"posted",lines:[
 {item:"i1",qty:9,convFactor:20,stockQty:180,price:1700,net:15300,discount:0,tax:0,total:15300},
 {item:"i3",qty:2,convFactor:1,stockQty:2,price:1000,net:2000,discount:0,tax:0,total:2000}]};
const poItem={...po6,item:"i1"};
assert("bill match totals only purchase-order item lines", billMatchTotals(multiBill,poItem).stockQty===180&&billMatchTotals(multiBill,poItem).netDisc===15300);
assert("three-way multi-line bill matched", threeWayMatch(poItem,gr6,[multiBill],{priceTolPct:2,priceTolAmt:500,qtyTol:0}).status==="matched");
const grouped=groupDocImportRows([
 {ref:"INV-1",partyName:"A",date:"2026-12-01",branch:"b1"},
 {ref:"INV-1",partyName:"A",date:"2026-12-01",branch:"b1"},
 {ref:"",partyName:"A",date:"2026-12-01",branch:"b1"},
 {ref:"",partyName:"A",date:"2026-12-01",branch:"b1"}]);
assert("import grouping ref only", grouped.length===3&&grouped[0].rows.length===2);

const so8={id:"SO-T",date:"2026-12-26",status:"confirmed",policy:"delivered",lines:[
 {lineKey:"SO-T-L1",item:"i1",description:"A",qty:100,price:10,discount:0,taxRate:14,account:"4010"},
 {lineKey:"SO-T-L2",item:"",description:"Service",qty:1,price:500,discount:0,taxRate:0,account:"4020"}]};
const dn8=[{id:"DN-T",soId:"SO-T",lines:[{lineKey:"SO-T-L1",item:"i1",qty:40,stockPortion:40,cost:3200}]}];
const inv8=[{id:"INV-T",soId:"SO-T",state:"draft",lines:[{soLineKey:"SO-T-L1",item:"i1",qty:25}]}];
const pr8=soProgress(so8,dn8,inv8);
assert("so progress delivered billed", pr8.delivered===40&&pr8.invoiced===25&&pr8.remainingDeliveryQty===61);
assert("so delivered uninvoiced", pr8.lines[0].deliveredUninvoiced===15&&invoiceableQty(so8,pr8.lines[0])===15);
assert("so service not invoiceable before delivery", invoiceableQty(so8,pr8.lines[1])===0);
assert("so partial status", soStatus(so8,dn8,inv8)==="partial");
const soOrdered={...so8,policy:"ordered"};
assert("ordered policy invoices remaining", invoiceableQty(soOrdered,pr8.lines[0])===75);
assert("delivery split already invoiced", deliverySplit({...pr8.lines[0],invoicedUndelivered:10},30).stockPortion===20);
const plan8=reservationPlan([{id:"i1",qty:70}],[
 {id:"SO-A",date:"2026-12-20",status:"confirmed",policy:"delivered",lines:[{lineKey:"A1",item:"i1",qty:50,price:10}]},
 {id:"SO-B",date:"2026-12-21",status:"confirmed",policy:"delivered",lines:[{lineKey:"B1",item:"i1",qty:50,price:10}]},
 {id:"SO-D",date:"2026-12-19",status:"draft",policy:"delivered",lines:[{lineKey:"D1",item:"i1",qty:50,price:10}]}],[]);
assert("reservation oldest partial shortage", plan8.byItem.i1===70&&plan8.shortageByItem.i1===30&&plan8.byOrder["SO-B"].B1.reserved===20);
assert("available after reservation zero", availableQty({id:"i1",qty:70},[{id:"SO-A",date:"2026-12-20",status:"confirmed",lines:[{lineKey:"A1",item:"i1",qty:50,price:10}]}],[])===20);
const mig8=migratePhase8({accounts:[],invoices:[],bills:[],seq:{}});
assert("phase8 migration account arrays", mig8.phase8&&mig8.accounts.some(a=>a.code==="1045")&&mig8.salesOrders.length===0&&mig8.seq.so===1);
const soDone={...so8,lines:[so8.lines[0]]};
assert("so completed status", soStatus(soDone,[{soId:"SO-T",lines:[{lineKey:"SO-T-L1",qty:100,stockPortion:100,cost:8000}]}], [{soId:"SO-T",lines:[{soLineKey:"SO-T-L1",qty:100}]}])==="completed");
assert("so closed releases status", soStatus({...so8,status:"closed"},[],[])==="closed");

const rp9=reorderPlan(
 [{id:"i3",qty:38,min:60,reorderMax:160,safetyStock:25,leadDays:4,avgDaily:8,packMultiple:10,preferredSupplier:"s2"},
  {id:"i1",qty:420,min:100,reorderMax:600,safetyStock:60,leadDays:5,avgDaily:18,packMultiple:20,preferredSupplier:"s1"}],
 [{id:"SO-9",date:"2026-12-27",status:"confirmed",policy:"delivered",lines:[{lineKey:"L1",item:"i1",qty:50,price:10}]}],
 [],
 [{id:"PO-9",item:"i3",qty:2,convFactor:1,stockQty:2,status:"confirmed"},
  {id:"PO-X",item:"i3",qty:99,convFactor:1,stockQty:99,status:"cancelled"}],
 [{poId:"PO-9",status:"posted",acceptedStockQty:0}],"2026-12-27");
assert("reorder projected incoming demand", rp9[0].projected===40&&rp9[1].projected===370&&rp9[1].demand===50);
assert("reorder threshold safety lead avg", rp9[0].reorderPoint===57&&rp9[0].threshold===60&&rp9[1].threshold===150);
assert("reorder suggested to max pack rounded", rp9[0].suggested===120&&rp9[1].suggested===0&&rp9[0].priority==="order");
assert("reorder days cover stockout", rp9[0].daysCover===4.8&&rp9[0].stockoutDate==="2026-12-31");
const qt9={id:"QT-T",status:"open",validTill:"2027-01-10",lines:[
 {item:"i1",qty:10,price:100,discount:0,taxRate:14},{item:"i2",qty:10,price:200,discount:0,taxRate:14,alternative:true}]};
assert("quote alternative excluded", quoteTotals(qt9.lines).total===1140&&quoteTotals(qt9.lines).alternativeTotal===2280);
assert("quote open converts expired not", canConvertQuote(qt9,"2026-12-27")&&quoteStatus(qt9,"2027-01-11")==="expired"&&!canConvertQuote(qt9,"2027-01-11"));
assert("quote converted once guard", !canConvertQuote({...qt9,soId:"SO-1"},"2026-12-27"));
const sq9=[
 {id:"SQT-A",sup:"s2",date:"2026-12-26",validTill:"2027-01-05",deliveryDate:"2027-01-02",paymentDays:30,freight:300,status:"open",
  lines:[{item:"i3",qty:12,price:215,discount:0,taxRate:14,convFactor:1,stockQty:12}]},
 {id:"SQT-B",sup:"s1",date:"2026-12-26",validTill:"2027-01-03",deliveryDate:"2026-12-31",paymentDays:14,freight:0,status:"open",
  lines:[{item:"i3",qty:12,price:228,discount:0,taxRate:14,convFactor:1,stockQty:12}]},
 {id:"SQT-E",sup:"s1",date:"2026-12-01",validTill:"2026-12-10",deliveryDate:"2026-12-05",paymentDays:60,freight:0,status:"open",
  lines:[{item:"i3",qty:12,price:100,discount:0,taxRate:14,convFactor:1,stockQty:12}]}];
const cmp9=compareSupplierQuotes(sq9,"i3","2026-12-27");
assert("supplier compare landed freight expired excluded", cmp9.length===2&&cmp9.some(r=>r.quoteId==="SQT-A"&&r.landedUnit===240));
assert("supplier compare cheapest score flags", cmp9.some(r=>r.cheapest&&r.quoteId==="SQT-B")&&cmp9.some(r=>r.bestScore));
assert("supplier quote total freight", supplierQuoteTotals(sq9[0]).total===3241.2);
assert("supplier convert selected once", canConvertSupplierQuote({...sq9[0],status:"selected"},"2026-12-27")&&!canConvertSupplierQuote({...sq9[0],status:"selected",poIds:["PO-1"]},"2026-12-27"));
const mig9=migratePhase9({items:[{id:"i1",qty:5,min:2}],seq:{}});
assert("phase9 migration defaults", mig9.phase9&&mig9.quotations.length===0&&mig9.supplierQuotes.length===0&&mig9.seq.qt===1&&mig9.items[0].reorderMax===5);

const lists10=[
 {id:"PL-R",name:"Retail",type:"selling",enabled:true,isDefault:true,validFrom:"2026-01-01",validTo:"",lines:[{item:"i1",price:480,minQty:0,maxQty:0}]},
 {id:"PL-W",name:"Wholesale",type:"selling",enabled:true,isDefault:false,validFrom:"2026-01-01",validTo:"",lines:[
  {item:"i1",price:465,minQty:0,maxQty:39},{item:"i1",price:450,minQty:40,maxQty:0}]},
 {id:"PL-X",name:"Expired",type:"selling",enabled:true,isDefault:false,validFrom:"2025-01-01",validTo:"2025-12-31",lines:[{item:"i1",price:100,minQty:0,maxQty:0}]}];
const item10={id:"i1",category:"main",salePrice:500,cost:300};
const custW={id:"c1",group:"wholesale",priceListId:"PL-W"};
const rTier=resolvePrice({item:item10,qty:40,date:"2026-12-27",party:custW,lists:lists10,rules:[]});
assert("party default list qty tier", rTier.priceListId==="PL-W"&&rTier.basePrice===450&&rTier.listReason==="partyDefault");
const rRetail=resolvePrice({item:item10,qty:10,date:"2026-12-27",party:{id:"c2",group:"retail"},lists:lists10,rules:[]});
assert("default list fallback", rRetail.priceListId==="PL-R"&&rRetail.basePrice===480);
const rExpired=resolvePrice({item:item10,qty:10,date:"2026-12-27",party:{id:"c9",priceListId:"PL-X"},lists:lists10,rules:[]});
assert("expired party list falls to default", rExpired.priceListId==="PL-R"&&rExpired.basePrice===480);
const rules10=[
 {id:"PR-CAT",title:"cat",enabled:true,side:"selling",applyOn:"category",category:"main",minQty:50,resultType:"discountPct",value:3,priority:5,stackable:true,validFrom:"2026-01-01"},
 {id:"PR-ITEM",title:"item",enabled:true,side:"selling",applyOn:"item",item:"i1",partyGroup:"wholesale",priceListId:"PL-W",minQty:100,resultType:"discountPct",value:5,priority:10,stackable:false,validFrom:"2026-01-01",minMarginPct:20},
 {id:"PR-COUPON",title:"coupon",enabled:true,side:"selling",applyOn:"all",resultType:"discountPct",value:2,priority:1,stackable:true,coupon:"SAMPLE10",validFrom:"2026-01-01"}];
const rSingle=resolvePrice({item:item10,qty:100,date:"2026-12-27",party:custW,lists:lists10,rules:rules10,coupon:"SAMPLE10"});
assert("non-stackable highest priority stands alone", rSingle.applied.length===1&&rSingle.applied[0]==="PR-ITEM"&&rSingle.unitPrice===427.5&&rSingle.discountTotal===2250);
const rStack=resolvePrice({item:item10,qty:50,date:"2026-12-27",party:{id:"c2",group:"retail"},lists:lists10,rules:rules10,coupon:"sample10"});
assert("stackable rules compound", rStack.applied.join(",")==="PR-CAT,PR-COUPON"&&rStack.unitPrice===456.29);
const rNext=resolvePrice({item:item10,qty:90,date:"2026-12-27",party:custW,lists:lists10,rules:rules10});
assert("next tier suggestion", rNext.nextTier&&rNext.nextTier.ruleId==="PR-ITEM"&&rNext.nextTier.needed===10);
const freeRule=[{id:"PR-FREE",title:"free",enabled:true,side:"selling",applyOn:"item",item:"i1",minQty:10,resultType:"freeItem",buyQty:10,freeQty:1,priority:8,stackable:false,validFrom:"2026-01-01"}];
const rFree=resolvePrice({item:item10,qty:25,date:"2026-12-27",party:custW,lists:lists10,rules:freeRule});
assert("free item floor groups", rFree.freeQty===2&&rFree.unitPrice===465);
const marginRule=[{id:"PR-M",title:"margin",enabled:true,side:"selling",applyOn:"item",item:"i1",resultType:"discountPct",value:50,priority:9,stackable:false,minMarginPct:20,clampMargin:true,validFrom:"2026-01-01"}];
const rMargin=resolvePrice({item:item10,qty:10,date:"2026-12-27",party:custW,lists:lists10,rules:marginRule});
assert("margin floor clamp", rMargin.marginWarning&&rMargin.unitPrice===360&&rMargin.floorPrice===360);
const roundRule=[{id:"PR-R",title:"round",enabled:true,side:"selling",applyOn:"all",resultType:"discountPct",value:20,priority:9,stackable:false,roundTo:10,extraFee:-0.01,validFrom:"2026-01-01"}];
const rRound=resolvePrice({item:{id:"i9",category:"x",salePrice:13.5,cost:5},qty:1,date:"2026-12-27",party:{id:"c2"},lists:[],rules:roundRule});
assert("round then extra fee", rRound.unitPrice===9.99);
const pricedLines=applyPricingToLines([
 {item:"i1",description:"A",qty:100,price:999,discount:0,taxRate:14,account:"4010"},
 {item:"",description:"Service",qty:1,price:500,discount:0,taxRate:0,account:"4020"}],
 {side:"selling",party:custW,branch:"b1",channel:"",coupon:"",priceListId:"",date:"2026-12-27",lists:lists10,rules:rules10,items:[item10]});
assert("apply pricing lines base discount trace", pricedLines[0].price===450&&pricedLines[0].discount===2250&&pricedLines[0].appliedRules[0]==="PR-ITEM"&&pricedLines[1].price===500);
assert("validate rule discount pct", validatePricingRule({title:"x",applyOn:"all",resultType:"discountPct",value:120}).includes("discountPct"));
assert("validate list qty range", validatePriceList({name:"x",lines:[{item:"i1",price:10,minQty:50,maxQty:10}]}).includes("line1:qtyRange"));
assert("overlap warning same priority", pricingOverlapWarnings([
 {id:"A",enabled:true,side:"selling",applyOn:"item",item:"i1",priority:5,validFrom:"2026-01-01"},
 {id:"B",enabled:true,side:"selling",applyOn:"item",item:"i1",priority:5,validFrom:"2026-06-01"}]).length===1);
const mig10=migratePhase10({customers:[{id:"c1"}],suppliers:[{}],items:[{id:"i1"}],seq:{}});
assert("phase10 migration defaults", mig10.phase10&&mig10.priceLists.length===0&&mig10.pricingRules.length===0&&mig10.seq.pl===1&&mig10.customers[0].group==="");

const cust11={id:"c1",group:"wholesale",creditLimit:120000,overdueLimit:40000};
const cfg11={mode:"warn",includeOrders:true,overdueBlock:false,companyLimit:5000,groupLimits:{wholesale:200000,retail:50000}};
assert("customer limit beats group/company", creditLimitFor(cust11,cfg11).limit===120000&&creditLimitFor(cust11,cfg11).source==="customer");
assert("group limit fallback", creditLimitFor({id:"c9",group:"retail",creditLimit:0},cfg11).limit===50000);
assert("company limit fallback", creditLimitFor({id:"c9",group:"x",creditLimit:0},cfg11).source==="company");
const inv11=[{id:"INV-1",cust:"c1",state:"posted",date:"2026-12-01",due:"2026-12-10",total:96000,paid:40000,returned:0,
 lines:[{item:"i1",qty:50,stockQty:50,price:480,net:24000,discount:0,taxRate:0,tax:0,total:24000,account:"4010"},
        {item:"i2",qty:150,stockQty:150,price:480,net:72000,discount:0,taxRate:0,tax:0,total:72000,account:"4010"}]}];
const so11=[{id:"SO-1",cust:"c1",status:"confirmed",lines:[{item:"i1",qty:50,price:480,discount:0,taxRate:14}]}];
const exp11=customerExposure("c1",inv11,so11,cfg11,"2026-12-27","");
assert("exposure open+overdue+orders", exp11.open===56000&&exp11.overdue===56000&&exp11.orderExposure===27360&&exp11.total===83360);
const chk11=creditCheck({customer:cust11,settings:cfg11,invoices:inv11,orders:so11,amount:50000,asOf:"2026-12-27",stage:"invoice"});
assert("credit warn over limit and overdue", chk11.decision==="warn"&&chk11.over===13360&&chk11.overdueOver===16000&&chk11.available===36640);
const chkBlock=creditCheck({customer:{...cust11,creditHold:true,holdReason:"late"},settings:cfg11,invoices:inv11,orders:so11,amount:1,asOf:"2026-12-27",stage:"invoice"});
assert("credit hold hard blocks", chkBlock.decision==="block"&&chkBlock.reasons.includes("hold"));
const chkBypass=creditCheck({customer:{...cust11,bypassOrderCheck:true,overdueLimit:999999},settings:{...cfg11,mode:"block"},invoices:inv11,orders:so11,amount:50000,asOf:"2026-12-27",stage:"order"});
assert("order bypass moves check to invoice", chkBypass.bypass&&chkBypass.decision==="ok");
const notes11=[{docId:"INV-1",lines:[{item:"i1",returnedQty:5}]}];
const rmas11=[{id:"RMA-9",invoiceId:"INV-1",item:"i1",qty:5,status:"requested"}];
const rq11=returnableQty(inv11[0],"i1",notes11,rmas11,"");
assert("returnable subtracts noted and reserved", rq11.invoiced===50&&rq11.noted===5&&rq11.reserved===5&&rq11.remaining===40);
const rma11={id:"RMA-T",invoiceId:"INV-1",item:"i1",qty:5,reason:"damaged",action:"replace",disposition:"quarantine",restockingPct:10,status:"requested"};
const rt11=returnTotals(rma11,inv11[0]);
assert("return gross fee credit", rt11.gross===2400&&rt11.fee===240&&rt11.creditAmount===2160);
const plan11=settlementPlan(rma11,inv11[0]);
assert("settlement quarantine replacement no restock", plan11.quarantineQty===5&&plan11.restockQty===0&&plan11.createsCredit&&plan11.createsReplacement);
const v11=validateReturn({...rma11,qty:41},inv11[0],notes11,rmas11,{returnWindowDays:30},"2026-12-27");
assert("validate return qty above returnable", v11.errors.includes("qtyAboveReturnable"));
const vLate=validateReturn(rma11,inv11[0],[],[],{returnWindowDays:10},"2026-12-27");
assert("outside window warning not silent", vLate.warnings.length===1&&vLate.errors.length===0);
assert("return lifecycle transitions", canTransitionReturn("requested","approved")&&canTransitionReturn("inspected","settled")&&!canTransitionReturn("requested","settled"));
const mig11=migratePhase11({customers:[{id:"c1"}],items:[{id:"i1"}],accounts:[],seq:{}});
assert("phase11 migration defaults", mig11.phase11&&mig11.returns.length===0&&mig11.seq.rma===1&&mig11.creditSettings.mode==="warn"&&mig11.accounts.some(a=>a.code==="1046"));

const term3070={id:"PT-T",name:"30/70",side:"both",lines:[{pct:30,basis:"invoiceDays",value:0,label:"مقدم"},{pct:70,basis:"invoiceDays",value:30,label:"باقي"}],earlyPct:0,earlyDays:0};
assert("term validate ok", validatePaymentTerm(term3070).length===0);
assert("term pct sum guard", validatePaymentTerm({...term3070,lines:[{pct:30,basis:"invoiceDays",value:0}]}).some(e=>e.startsWith("pctSum100")));
const ins12=buildInstallments(100001,"2026-12-27",term3070);
assert("installments 30/70 dates amounts", ins12[0].amount===30000.3&&ins12[0].due==="2026-12-27"&&ins12[1].amount===70000.7&&ins12[1].due==="2027-01-26");
assert("installments sum exact last absorbs", ins12.reduce((s,x)=>s+x.amount,0)===100001);
assert("eom days due", termDueDate("2026-12-10",{basis:"eomDays",value:10})==="2027-01-10");
assert("eom months due", termDueDate("2026-12-10",{basis:"eomMonths",value:1})==="2027-01-31");
assert("day next month due", termDueDate("2026-12-27",{basis:"dayNextMonth",value:10})==="2027-01-10");
assert("parse term lines", parseTermLines("30:invoiceDays:0:مقدم, 70:eomMonths:1:باقي")[1].basis==="eomMonths");
const doc12={id:"INV-12",cust:"c1",state:"posted",date:"2026-12-01",due:"2026-12-31",total:100000,paid:30000,returned:0,earlyDiscountTaken:0,
 installments:buildInstallments(100000,"2026-12-01",term3070)};
const st12=installmentStatus(doc12,"2027-01-15");
assert("installment covered oldest first", st12[0].status==="paid"&&st12[1].open===70000&&st12[1].status==="overdue"&&st12[1].daysLate===15);
const earlyTerm={id:"PT-E",name:"2/10",lines:[{pct:100,basis:"invoiceDays",value:30}],earlyPct:2,earlyDays:10};
const earlyDoc={id:"INV-E",state:"posted",date:"2026-12-20",due:"2027-01-19",total:50000,paid:0,returned:0,earlyDiscountTaken:0};
const ep=earlyDiscountPlan(earlyDoc,earlyTerm,"2026-12-27");
assert("early discount eligible", ep.eligible&&ep.amount===1000&&ep.deadline==="2026-12-30"&&ep.netToPay===49000);
assert("early discount window closed", !earlyDiscountPlan(earlyDoc,earlyTerm,"2026-12-31").eligible);
assert("doc open subtracts early taken", docOpen({...earlyDoc,earlyDiscountTaken:1000,paid:49000})===0);
const remInv=[{id:"INV-R1",cust:"c1",branch:"b1",state:"posted",date:"2026-11-27",due:"2026-12-27",total:10000,paid:0,returned:0,
  installments:[{n:1,label:"",pct:100,due:"2026-12-27",amount:10000}]},
 {id:"INV-R2",cust:"c1",branch:"b1",state:"posted",date:"2026-11-01",due:"2026-12-01",total:20000,paid:0,returned:0,promiseDate:"2027-01-05",
  installments:[{n:1,label:"",pct:100,due:"2026-12-01",amount:20000}]},
 {id:"INV-R3",cust:"c1",branch:"b1",state:"posted",date:"2026-12-01",due:"2026-12-20",total:5000,paid:5000,returned:0,
  installments:[{n:1,label:"",pct:100,due:"2026-12-20",amount:5000}]},
 {id:"INV-R4",cust:"c1",branch:"b1",state:"posted",date:"2026-12-01",due:"2026-12-20",total:7000,paid:0,returned:0,reminderStop:true,
  installments:[{n:1,label:"",pct:100,due:"2026-12-20",amount:7000}]}];
const rq12=reminderQueue(remInv,{levels:[-5,0,3,14,30],enabled:true},"2026-12-27",[]);
assert("reminder queue due and snoozed only", rq12.length===2&&rq12.some(q=>q.docId==="INV-R1"&&q.level===0&&q.tone==="dueToday"));
assert("reminder promise snoozes escalate", rq12.some(q=>q.docId==="INV-R2"&&q.snoozed&&q.level===14));
assert("reminder disabled empty", reminderQueue(remInv,{levels:[0],enabled:false},"2026-12-27",[]).length===0);
const bill12={id:"BILL-12",sup:"s1",state:"posted",date:"2026-12-05",due:"2027-01-04",total:22800,paid:0,returned:0,poId:"PO-1",
 lines:[{item:"i1",qty:20,stockQty:20,price:1000,net:20000,discount:0,taxRate:14,tax:2800,total:22800,account:"1040"}]};
const pret12={id:"PRT-T",billId:"BILL-12",item:"i1",qty:5,reason:"damaged",action:"replace",status:"requested"};
const prq=purchaseReturnable(bill12,"i1",[{docId:"BILL-12",lines:[{item:"i1",returnedQty:2}]}],
 [{id:"PRT-9",billId:"BILL-12",item:"i1",qty:3,status:"approved"}],"");
assert("purchase returnable subtracts noted reserved", prq.invoiced===20&&prq.noted===2&&prq.reserved===3&&prq.remaining===15);
const prt=purchaseReturnTotals(pret12,bill12);
assert("purchase return gross stock grir", prt.gross===5700&&prt.stockOut===5&&prt.grirPath&&prt.createsReplacement);
assert("price only no stock out", purchaseReturnTotals({...pret12,action:"priceOnly"},bill12).stockOut===0);
assert("validate purchase return qty guard", validatePurchaseReturn({...pret12,qty:19},bill12,
 [{docId:"BILL-12",lines:[{item:"i1",returnedQty:2}]}],[]).errors.includes("qtyAboveReturnable"));
assert("purchase return lifecycle", canTransitionPurchaseReturn("approved","shipped")&&canTransitionPurchaseReturn("shipped","settled")&&!canTransitionPurchaseReturn("requested","settled"));
const mig12=migratePhase12({customers:[{id:"c1",terms:30}],suppliers:[{id:"s1"}],invoices:[{id:"INV-1",date:"2026-12-01",due:"2026-12-31",total:1000,state:"posted"}],
 bills:[],accounts:[],seq:{}});
assert("phase12 migration defaults", mig12.phase12&&mig12.paymentTerms.length===8&&mig12.customers[0].paymentTermId==="PT-30"
 &&mig12.invoices[0].installments[0].amount===1000&&mig12.seq.prt===1&&mig12.accounts.some(a=>a.code==="5100"));

const fa1={id:"FA-T1",code:"FA-T1",name:"Machine",category:"معدات",branch:"b1",purchaseDate:"2026-11-20",
 inServiceDate:"2026-12-01",cost:120000,salvage:12000,lifeMonths:60,method:"straight",decliningPct:0,
 status:"active",accumDep:0,openingAccum:0};
assert("straight monthly charge", assetMonthlyCharge(fa1,"2026-12","prorata")===1800);
assert("straight before in-service zero", assetMonthlyCharge(fa1,"2026-11","prorata")===0);
assert("straight cap at cost minus salvage", assetMonthlyCharge(fa1,"2031-11","prorata",107100)===900);
assert("fully depreciated charge zero", assetMonthlyCharge(fa1,"2031-12","prorata",108000)===0
 && assetStatus({...fa1,accumDep:108000})==="fullyDepreciated");
assert("disposed no depreciation", assetMonthlyCharge({...fa1,status:"disposed"},"2026-12","prorata")===0);
const faMid={...fa1,inServiceDate:"2026-12-16"};
assert("first month pro-rata by days", assetMonthlyCharge(faMid,"2026-12","prorata")===929.03);
assert("first month full policy", assetMonthlyCharge(faMid,"2026-12","full")===1800);
assert("pro-rata only first month", assetMonthlyCharge(faMid,"2027-01","prorata")===1800);
const faDec={id:"FA-T2",code:"FA-T2",name:"Fridge",category:"معدات",branch:"b3",purchaseDate:"2026-10-25",
 inServiceDate:"2026-11-01",cost:100000,salvage:10000,lifeMonths:60,method:"declining",decliningPct:20,
 status:"active",accumDep:0,openingAccum:0};
assert("declining monthly on NBV", assetMonthlyCharge(faDec,"2026-11","prorata")===1666.67);
assert("declining falls as NBV falls", assetMonthlyCharge(faDec,"2027-11","prorata",50000)===833.33);
assert("declining final life month caps to salvage", assetMonthlyCharge(faDec,"2031-10","prorata",85000)===5000);
assert("validate asset ok", validateAsset(fa1,[fa1]).length===0);
assert("validate asset unique code", validateAsset({...fa1,id:"FA-X"},[fa1]).includes("codeUnique"));
assert("validate salvage below cost", validateAsset({...fa1,salvage:120000},[]).includes("salvage"));
assert("validate in-service after purchase", validateAsset({...fa1,inServiceDate:"2026-11-01"},[]).includes("inServiceBeforePurchase"));
assert("validate declining pct", validateAsset({...faDec,decliningPct:0},[]).includes("decliningPct"));
const acq=acquisitionLines({cost:50000,openingAccum:10000},"2010");
assert("acquisition lines balanced with opening accum",
 acq.reduce((s,l)=>s+l[1],0)===50000&&acq.reduce((s,l)=>s+l[2],0)===50000
 &&acq.some(l=>l[0]==="1070"&&l[2]===10000)&&acq.some(l=>l[0]==="2010"&&l[2]===40000));
assert("acquisition lines no accum two lines", acquisitionLines({cost:50000,openingAccum:0},"1020").length===2);
const prev13=depreciationPreview([fa1,faDec],"2026-12","prorata",[]);
assert("depreciation preview per asset total", prev13.lines.length===2&&prev13.total===3466.67
 &&prev13.lines[0].nbvAfter===118200&&!prev13.duplicate);
assert("duplicate run blocked in preview",
 depreciationPreview([fa1],"2026-12","prorata",[{month:"2026-12",status:"posted"}]).duplicate);
assert("reversed run allows rerun",
 !depreciationPreview([fa1],"2026-12","prorata",[{month:"2026-12",status:"reversed"}]).duplicate);
assert("validate run approver differs",
 validateDepreciationRun(prev13,"Ahmed","Ahmed").includes("approverDiffers"));
assert("validate run duplicate and empty",
 validateDepreciationRun({...prev13,duplicate:true},"A","B").includes("duplicateRun")
 &&validateDepreciationRun({month:"2026-12",total:0,duplicate:false},"A","B").includes("emptyRun"));
assert("validate run ok", validateDepreciationRun(prev13,"A","B").length===0);
const gain13=disposalPlan({cost:90000,accumDep:30000},75000,"1020");
assert("disposal gain balanced", gain13.nbv===60000&&gain13.gain===15000&&gain13.loss===0
 &&gain13.debit===gain13.credit&&gain13.lines.some(l=>l[0]==="4050"&&l[2]===15000)
 &&gain13.lines.some(l=>l[0]==="1050"&&l[2]===90000)&&gain13.lines.some(l=>l[0]==="1070"&&l[1]===30000));
const loss13=disposalPlan({cost:90000,accumDep:30000},45000,"1010");
assert("disposal loss balanced", loss13.loss===15000&&loss13.debit===90000&&loss13.credit===90000
 &&loss13.lines.some(l=>l[0]==="5110"&&l[1]===15000));
const scrap13=disposalPlan({cost:90000,accumDep:30000},0,"1020");
assert("disposal scrap no proceeds line", scrap13.loss===60000&&scrap13.debit===scrap13.credit
 &&!scrap13.lines.some(l=>l[0]==="1020"));
const even13=disposalPlan({cost:20000,accumDep:18000},2000,"1030");
assert("disposal at NBV no gain loss", even13.gainLoss===0&&even13.debit===even13.credit);
const reg13=assetRegisterTotals([fa1,faDec,{...fa1,id:"FA-D",code:"FA-D",status:"disposed"}]);
assert("register totals exclude disposed", reg13.total.count===2&&reg13.total.cost===220000
 &&reg13.byBranch.length===2&&reg13.byCategory[0].nbv===220000);
assert("fully depreciated in use list", fullyDepreciatedInUse([fa1,{...fa1,id:"FA-F",accumDep:108000}]).length===1);
const fc13=assetForecast([fa1],"2026-12","prorata",12);
assert("forecast 12 months straight", fc13.length===12&&fc13[0].total===1800&&fc13[11].cumulative===21600);
const fcCap=assetForecast([{...fa1,accumDep:107100}],"2026-12","prorata",12);
assert("forecast caps at depreciable", fcCap[0].total===900&&fcCap[11].cumulative===900);
assert("month helpers", monthEndIso("2027-02")==="2027-02-28"&&addMonthsToMonth("2026-12",1)==="2027-01");
const mig13=migratePhase13({accounts:[],seq:{}});
assert("phase13 migration defaults", mig13.phase13&&mig13.fixedAssets.length===0
 &&mig13.depreciationRuns.length===0&&mig13.assetSettings.firstMonthPolicy==="prorata"
 &&mig13.accounts.some(a=>a.code==="4050")&&mig13.accounts.some(a=>a.code==="5110")
 &&mig13.accounts.some(a=>a.code==="1050")&&mig13.seq.asset===1);
const migChain13=migratePhase12({customers:[],suppliers:[],invoices:[],bills:[],accounts:[],seq:{}});
assert("phase12 backup migrates to phase13", migChain13.phase13&&migChain13.fixedAssets.length===0);
assert("disposal rows gain loss", disposalRows([{id:"FA-D",code:"FA-D",name:"Old",status:"disposed",
 disposal:{date:"2026-12-20",buyer:"Buyer",proceeds:75000,nbv:60000,gainLoss:15000,journalId:"JE-9"}}])[0].gainLoss===15000);

const acc14=[{code:"4010",name:"Sales",type:"income"},{code:"5030",name:"Rent",type:"expense"},
 {code:"1010",name:"Cash",type:"asset"}];
const br14=[{id:"b1",name:"Main"},{id:"b2",name:"Second"}];
const jr14=[
 {date:"2026-11-10",branch:"b1",lines:[{acc:"1030",debit:100000,credit:0},{acc:"4010",debit:0,credit:100000}]},
 {date:"2026-12-10",branch:"b1",lines:[{acc:"1030",debit:120000,credit:0},{acc:"4010",debit:0,credit:120000}]},
 {date:"2026-12-02",branch:"b1",lines:[{acc:"5030",debit:23000,credit:0},{acc:"1020",debit:0,credit:23000}]},
 {date:"2026-12-10",branch:"b2",lines:[{acc:"1030",debit:50000,credit:0},{acc:"4010",debit:0,credit:50000},
  {acc:"5030",debit:10000,credit:0},{acc:"1020",debit:0,credit:10000}]}];
const bud14=[{id:"B1",account:"4010",branch:"b1",month:"2026-11",amount:90000},
 {id:"B2",account:"4010",branch:"b1",month:"2026-12",amount:100000},
 {id:"B3",account:"4010",branch:"b2",month:"2026-12",amount:60000},
 {id:"B4",account:"5030",branch:"b1",month:"2026-12",amount:20000}];
const bvInc=budgetVariance(100000,120000,"income");
assert("variance revenue over favorable", bvInc.variance===20000&&bvInc.variancePct===20
 &&bvInc.favorable===true&&bvInc.status==="favorable");
const bvExp=budgetVariance(20000,23000,"expense");
assert("variance expense over unfavorable", bvExp.variance===3000&&bvExp.variancePct===15
 &&bvExp.favorable===false&&bvExp.status==="unfavorable");
assert("variance expense under favorable", budgetVariance(20000,18000,"expense").favorable===true
 &&budgetVariance(20000,18000,"expense").variancePct===-10);
assert("variance revenue under unfavorable", budgetVariance(100000,80000,"income").favorable===false);
assert("variance on target neutral", budgetVariance(5000,5000,"expense").status==="onTarget"
 &&budgetVariance(5000,5000,"expense").favorable===null);
assert("variance zero budget pct null", budgetVariance(0,5000,"income").variancePct===null
 &&budgetVariance(0,5000,"income").favorable===true
 &&budgetVariance(0,5000,"expense").favorable===false);
assert("actual income sign month branch", budgetActual(jr14,"4010","income","all","2026-12","2026-12")===170000
 &&budgetActual(jr14,"4010","income","b1","2026-12","2026-12")===120000
 &&budgetActual(jr14,"4010","income","all","2026-11","2026-12")===270000);
assert("actual expense sign", budgetActual(jr14,"5030","expense","all","2026-12","2026-12")===33000
 &&budgetActual(jr14,"5030","expense","b2","2026-12","2026-12")===10000);
assert("budget sum of branches combined view", budgetForMonth(bud14,"4010","all","2026-12")===160000
 &&budgetForMonth(bud14,"4010","b1","2026-12")===100000);
const budComb=bud14.concat([{id:"B5",account:"4010",branch:"all",month:"2026-12",amount:150000}]);
assert("combined line overrides branch sum, branch view unchanged",
 budgetForMonth(budComb,"4010","all","2026-12")===150000
 &&budgetForMonth(budComb,"4010","b1","2026-12")===100000);
const rows14=budgetRows(bud14,jr14,acc14,"all","2026-12",10);
const rInc14=rows14.find(r=>r.account==="4010"),rExp14=rows14.find(r=>r.account==="5030");
assert("budget rows combined variance", rows14.length===2&&rInc14.budget===160000&&rInc14.actual===170000
 &&rInc14.variance===10000&&rInc14.variancePct===6.25&&rInc14.favorable===true&&!rInc14.alert);
assert("budget rows expense alert pct and exceeded", rExp14.alert
 &&rExp14.alertReasons.join("|")==="pct|exceeded"&&rExp14.variancePct===65);
const tot14=budgetTotals(rows14);
assert("budget totals net and alerts", tot14.incomeBudget===160000&&tot14.expenseActual===33000
 &&tot14.netBudget===140000&&tot14.netActual===137000&&tot14.netVariance===-3000&&tot14.alerts===1);
const rowsB1=budgetRows(bud14,jr14,acc14,"b1","2026-12",10);
assert("favorable large variance still alerts pct",
 rowsB1.find(r=>r.account==="4010").alert
 &&rowsB1.find(r=>r.account==="4010").alertReasons.join("|")==="pct");
assert("alert threshold configurable", budgetRows(bud14,jr14,acc14,"all","2026-12",70)
 .find(r=>r.account==="5030").alertReasons.join("|")==="exceeded");
assert("alert none within budget and threshold",
 !budgetAlert({type:"expense",budget:20000,actual:19000,variancePct:-5},10).alert
 &&!budgetAlert({type:"income",budget:0,actual:5000,variancePct:null},10).alert
 &&budgetAlert({type:"expense",budget:0,actual:5000,variancePct:null},10).reasons.join("|")==="exceeded");
assert("alert boundary equal threshold no pct alert",
 !budgetAlert({type:"income",budget:10000,actual:11000,variancePct:10},10).alert);
assert("validate budget line ok and guards",
 validateBudgetLine({account:"4010",branch:"all",month:"2026-12",amount:1000},acc14,br14).length===0
 &&validateBudgetLine({account:"1010",branch:"b1",month:"2026-12",amount:1000},acc14,br14).includes("account")
 &&validateBudgetLine({account:"4010",branch:"b1",month:"2026-13",amount:1000},acc14,br14).includes("month")
 &&validateBudgetLine({account:"4010",branch:"b1",month:"2026-12",amount:-5},acc14,br14).includes("amount")
 &&validateBudgetLine({account:"4010",branch:"b9",month:"2026-12",amount:1000},acc14,br14).includes("branch"));
const up14=bud14.map(b=>({...b}));
const upR=upsertBudget(up14,{id:"BX",account:"4010",branch:"b1",month:"2026-12",amount:110000});
assert("upsert updates same key no duplicate", !upR.created&&up14.length===4
 &&budgetForMonth(up14,"4010","b1","2026-12")===110000);
assert("upsert creates new key", upsertBudget(up14,{id:"B6",account:"5030",branch:"b2",
 month:"2026-12",amount:9000}).created&&up14.length===5);
assert("remove budget line", removeBudget(up14,"B6")&&up14.length===4&&!removeBudget(up14,"NOPE"));
let seq14=1;const bulk14=[];
const fillR=fillBudgetYear(bulk14,{account:"4010",branch:"all",year:"2027",amount:10000},
 ()=>"BUD-"+(seq14++));
assert("bulk fill 12 months", fillR.created===12&&bulk14.length===12
 &&budgetForMonth(bulk14,"4010","all","2027-01")===10000
 &&budgetForMonth(bulk14,"4010","all","2027-12")===10000);
const fillR2=fillBudgetYear(bulk14,{account:"4010",branch:"all",year:"2027",amount:12000},
 ()=>"BUD-"+(seq14++));
assert("bulk fill refill overwrites", fillR2.updated===12&&bulk14.length===12
 &&budgetForMonth(bulk14,"4010","all","2027-06")===12000);
const copy14=bud14.map(b=>({...b}));
copy14.push({id:"B7",account:"4010",branch:"b1",month:"2027-01",amount:1});
const copyR=copyBudgetMonth(copy14,"2026-12","2027-01",()=>"BUD-"+(seq14++));
assert("copy month overwrites target lines", copyR.copied===3
 &&budgetForMonth(copy14,"4010","b1","2027-01")===100000
 &&budgetForMonth(copy14,"5030","b1","2027-01")===20000
 &&copy14.filter(b=>b.month==="2027-01").length===3);
const budF=[];let seqF=1;
fillBudgetYear(budF,{account:"4010",branch:"all",year:"2026",amount:10000},()=>"F-"+(seqF++));
fillBudgetYear(budF,{account:"5030",branch:"all",year:"2026",amount:5000},()=>"F-"+(seqF++));
const jrF=[{date:"2026-06-15",branch:"b1",lines:[{acc:"1030",debit:66000,credit:0},
  {acc:"4010",debit:0,credit:66000}]},
 {date:"2026-06-20",branch:"b1",lines:[{acc:"5030",debit:33000,credit:0},
  {acc:"1020",debit:0,credit:33000}]}];
const ytd14=budgetYtd(budF,jrF,acc14,"all","2026-06",10);
const yInc=ytd14.rows.find(r=>r.account==="4010"),yExp=ytd14.rows.find(r=>r.account==="5030");
assert("ytd budget actual variance", ytd14.elapsedMonths===6&&ytd14.remainingMonths===6
 &&yInc.ytdBudget===60000&&yInc.ytdActual===66000&&yInc.variance===6000&&yInc.variancePct===10);
assert("forecast actual plus remaining budget", yInc.remainingBudget===60000
 &&yInc.fullYearBudget===120000&&yInc.forecast===126000&&yExp.forecast===63000);
assert("run-rate forecast annualizes ytd", yInc.runRate===132000&&yExp.runRate===66000);
assert("ytd totals net", ytd14.totals.ytdBudget.net===30000&&ytd14.totals.ytdActual.net===33000
 &&ytd14.totals.forecast.net===63000&&ytd14.totals.runRate.net===66000);
const mig14=migratePhase14({accounts:[],seq:{}});
assert("phase14 migration defaults empty budgets", mig14.phase14&&mig14.budgets.length===0
 &&mig14.budgetSettings.alertPct===10&&mig14.seq.budget===1);
const migOld=migratePhase14({accounts:[{code:"4010",type:"income"}],journal:[]});
assert("old backup without budgets loads empty", migOld.budgets.length===0&&migOld.phase14);
const migDup=migratePhase14({accounts:[],seq:{},budgetSettings:{alertPct:-5},budgets:[
 {account:"4010",branch:"b1",month:"2026-12",amount:1000},
 {account:"4010",branch:"b1",month:"2026-12",amount:500},
 {account:"4010",month:"2026-12",amount:-200},
 {account:"4010",branch:"b1",month:"2026-13",amount:999},
 {branch:"b1",month:"2026-12",amount:999}]});
assert("migration merges duplicates drops invalid clamps",
 migDup.budgets.length===2&&budgetForMonth(migDup.budgets,"4010","b1","2026-12")===1500
 &&migDup.budgets.some(b=>b.branch==="all"&&b.amount===0)&&migDup.budgetSettings.alertPct===10);
const migChain14=migratePhase13({accounts:[],seq:{}});
assert("phase13 workspace migrates to phase14", migChain14.phase13&&migChain14.phase14
 &&migChain14.budgets.length===0&&migChain14.budgetSettings.alertPct===10);
const sheet14=budgetSheetRows(bud14,jr14,acc14,"all","2026-12",10,"All branches combined");
const shInc=sheet14.find(r=>r[0]==="4010"),shExp=sheet14.find(r=>r[0]==="5030");
assert("export sheet rows shape and head", BUDGET_EXPORT_HEAD.length===16&&sheet14.length===2
 &&sheet14.every(r=>r.length===BUDGET_EXPORT_HEAD.length));
assert("export sheet month and ytd values", shInc[5]===160000&&shInc[6]===170000&&shInc[7]===10000
 &&shInc[8]===6.25&&shInc[10]===""&&shInc[11]===250000&&shInc[12]===270000
 &&shInc[13]===250000&&shInc[14]===270000&&shInc[15]===270000);
assert("export sheet alert reasons", shExp[10]==="pct|exceeded"&&shExp[9].includes("Unfavorable"));

const acc15=[{code:"5030",name:"rent",type:"expense"},{code:"2050",name:"accrued",type:"liab"},
 {code:"5060",name:"other",type:"expense"},{code:"1060",name:"prepaid",type:"asset"},
 {code:"4010",name:"sales",type:"income"}];
const br15=[{id:"b1",name:"Main"},{id:"b2",name:"Second"}];
const rent15={id:"RT-1",name:"Rent accrual",schedule:"monthly",startMonth:"2027-01",active:true,
 lines:[{account:"5030",debit:22000,credit:0,branch:"b1",dims:{costCenter:"cc1"},description:"rent"},
        {account:"2050",debit:0,credit:22000,branch:"b1",dims:{},description:"accrued"}]};
const ins15={id:"RT-2",name:"Insurance",schedule:"quarterly",startMonth:"2027-01",active:true,
 lines:[{account:"5060",debit:6000,credit:0,branch:"b2",dims:{},description:"insurance"},
        {account:"1060",debit:0,credit:6000,branch:"b2",dims:{},description:"prepaid"}]};
assert("recurring totals balanced", recurringTotals(rent15.lines).balanced
 &&recurringTotals(rent15.lines).debit===22000&&recurringTotals(rent15.lines).diff===0);
assert("validate template ok", validateRecurringTemplate(rent15,acc15,br15).length===0);
assert("validate unbalanced blocked", validateRecurringTemplate(
 {...rent15,lines:[rent15.lines[0],{...rent15.lines[1],credit:21000}]},acc15,br15).includes("unbalanced"));
assert("validate one line blocked", validateRecurringTemplate(
 {...rent15,lines:[rent15.lines[0]]},acc15,br15).includes("lines"));
assert("validate bad account and branch blocked", validateRecurringTemplate(
 {...rent15,lines:[{account:"9999",debit:5,credit:0,branch:"b9"},
  {account:"2050",debit:0,credit:5,branch:"b1"}]},acc15,br15).join(",")==="account,branch");
assert("validate both sides and zero blocked", validateRecurringTemplate(
 {...rent15,lines:[{account:"5030",debit:5,credit:5,branch:"b1"},
  {account:"2050",debit:0,credit:0,branch:"b1"}]},acc15,br15).includes("lineAmount")
 &&validateRecurringTemplate({...rent15,lines:[
  {account:"5030",debit:0,credit:0,branch:"b1"},
  {account:"2050",debit:0,credit:0,branch:"b1"}]},acc15,br15).includes("zero"));
assert("monthly due from start month", !recurringDue(rent15,"2026-12")
 &&recurringDue(rent15,"2027-01")&&recurringDue(rent15,"2027-02")&&recurringDue(rent15,"2028-06"));
assert("quarterly due jan apr jul oct", recurringDue(ins15,"2027-01")
 &&!recurringDue(ins15,"2027-02")&&!recurringDue(ins15,"2027-03")
 &&recurringDue(ins15,"2027-04")&&recurringDue(ins15,"2027-07")
 &&recurringDue(ins15,"2027-10")&&recurringDue(ins15,"2028-01"));
assert("quarterly cycle follows start month",
 recurringDue({...ins15,startMonth:"2027-02"},"2027-05")
 &&!recurringDue({...ins15,startMonth:"2027-02"},"2027-04"));
assert("inactive template never due", !recurringDue({...rent15,active:false},"2027-01"));
let seq15=1;const store15={recurringTemplates:[JSON.parse(JSON.stringify(rent15)),
 JSON.parse(JSON.stringify(ins15)),{...JSON.parse(JSON.stringify(rent15)),id:"RT-3",active:false}],
 recurringDrafts:[],recurringGeneratedKeys:[]};
const gen15=generateRecurringDrafts(store15,"2027-04","Preparer A",
 ()=>"RD-"+(seq15++),"2027-04-01",acc15,br15);
assert("generate creates due drafts only", gen15.created.length===2
 &&gen15.skipped.length===1&&gen15.skipped[0].reason==="inactive"
 &&store15.recurringDrafts.length===2&&store15.recurringGeneratedKeys.length===2);
const draft15=gen15.created.find(d=>d.templateId==="RT-1");
assert("draft snapshot status date preparer", draft15.status==="draft"
 &&draft15.date==="2027-04-30"&&draft15.period==="2027-04"
 &&draft15.preparer==="Preparer A"&&draft15.journalId==="");
const genDup=generateRecurringDrafts(store15,"2027-04","Preparer A",
 ()=>"RD-"+(seq15++),"2027-04-02",acc15,br15);
assert("duplicate generation blocked", genDup.created.length===0
 &&genDup.skipped.filter(x=>x.reason==="duplicate").length===2
 &&store15.recurringDrafts.length===2);
const genMay=generateRecurringDrafts(store15,"2027-05","Preparer A",
 ()=>"RD-"+(seq15++),"2027-05-01",acc15,br15);
assert("next month monthly due quarterly not", genMay.created.length===1
 &&genMay.created[0].templateId==="RT-1"
 &&genMay.skipped.some(x=>x.templateId==="RT-2"&&x.reason==="notDue"));
store15.recurringTemplates[0].lines[0].debit=99999;
assert("template edit does not change draft", draft15.lines[0].debit===22000);
assert("generate needs preparer and period",
 generateRecurringDrafts(store15,"2027-06","",null,"",acc15,br15).error==="preparer"
 &&generateRecurringDrafts(store15,"2027-13","Preparer A",null,"",acc15,br15).error==="period");
assert("approve same preparer blocked",
 approveRecurringDraft(draft15," preparer a ").error==="sameAsPreparer"
 &&draft15.status==="draft");
assert("post before approval blocked",
 canPostRecurringDraft(draft15,[]).includes("notApproved"));
assert("approve different name ok", approveRecurringDraft(draft15,"Approver B","2027-04-30").ok
 &&draft15.status==="approved"&&draft15.approver==="Approver B");
assert("approve twice blocked", approveRecurringDraft(draft15,"Approver C").error==="notDraft");
assert("approved draft can post unlocked", canPostRecurringDraft(draft15,[]).length===0);
assert("period lock blocks posting", canPostRecurringDraft(draft15,
 [{month:"2027-04",active:true}]).includes("periodLocked")
 &&canPostRecurringDraft(draft15,[{month:"2027-04",active:false}]).length===0);
const draftIns=gen15.created.find(d=>d.templateId==="RT-2");
assert("reject needs reason and different name",
 rejectRecurringDraft(draftIns,"Approver B","").error==="reason"
 &&rejectRecurringDraft(draftIns,"Preparer A","wrong").error==="sameAsPreparer"
 &&draftIns.status==="draft");
assert("reject with reason ok", rejectRecurringDraft(draftIns,"Approver B","wrong amount").ok
 &&draftIns.status==="rejected"&&draftIns.rejectReason==="wrong amount");
assert("rejected draft cannot post or regenerate",
 canPostRecurringDraft(draftIns,[]).includes("notApproved")
 &&generateRecurringDrafts(store15,"2027-04","Preparer A",null,"",acc15,br15)
   .skipped.some(x=>x.templateId==="RT-2"&&x.reason==="duplicate"));
markRecurringPosted(draft15,"JE-900","2027-04-30");
assert("mark posted links journal", draft15.status==="posted"&&draft15.journalId==="JE-900");
const jr15=[{id:"JE-900",date:draft15.date,branch:"b1",memo:draft15.memo,
 recurringTemplateId:draft15.templateId,recurringPeriod:draft15.period,
 lines:draft15.lines.map(l=>({acc:l.account,debit:l.debit,credit:l.credit,
  branch:l.branch,dims:l.dims}))}];
const td15=jr15.flatMap(j=>j.lines).reduce((s,l)=>s+l.debit,0);
const tc15=jr15.flatMap(j=>j.lines).reduce((s,l)=>s+l.credit,0);
assert("posted draft balanced trial balance zero", td15===22000&&tc15===22000&&td15-tc15===0);
const jrSplit=[{date:"2027-04-30",branch:"b1",lines:[
 {acc:"5030",debit:10000,credit:0,branch:"b2",dims:{}},
 {acc:"2050",debit:0,credit:10000,branch:"b1",dims:{}}]}];
assert("line branch drives budget actual", budgetActual(jrSplit,"5030","expense","b2","2027-04","2027-04")===10000
 &&budgetActual(jrSplit,"5030","expense","b1","2027-04","2027-04")===0
 &&budgetActual(jrSplit,"5030","expense","all","2027-04","2027-04")===10000);
assert("line branch drives dimension PL",
 dimensionPL(jrSplit,acc15,"branch","2027-04",br15,{channels:[],projects:[],costCenters:[]})
  .find(r=>r.id==="b2").expense===10000);
const mig15=migratePhase15({accounts:acc15,branches:br15,seq:{}});
assert("phase15 migration defaults empty", mig15.phase15
 &&mig15.recurringTemplates.length===0&&mig15.recurringDrafts.length===0
 &&mig15.recurringGeneratedKeys.length===0&&mig15.seq.rt===1&&mig15.seq.rdraft===1);
const oldJournal=[{id:"JE-1",date:"2026-12-01",branch:"b1",lines:[{acc:"5030",debit:5,credit:0}]}];
const migChain15=migratePhase14({accounts:acc15,branches:br15,seq:{},journal:oldJournal});
assert("v14 workspace migrates to v15 data untouched", migChain15.phase14&&migChain15.phase15
 &&migChain15.recurringTemplates.length===0&&migChain15.journal===oldJournal
 &&migChain15.journal[0].lines[0].debit===5);
const migKeep=migratePhase15({accounts:acc15,branches:br15,seq:{rt:9,rdraft:9},
 recurringTemplates:[rent15],recurringDrafts:[{id:"RD-7",templateId:"RT-1",period:"2027-01",
  lines:rent15.lines,preparer:"Preparer A",status:"approved",approver:"Approver B"}],
 recurringGeneratedKeys:[]});
assert("v15 backup roundtrip and keys rebuilt", migKeep.recurringTemplates.length===1
 &&migKeep.recurringDrafts[0].status==="approved"
 &&migKeep.recurringGeneratedKeys.includes("RT-1|2027-01")&&migKeep.seq.rt===9);
const sheet15=recurringSheetRows([rent15],[draft15],acc15,br15);
assert("recurring export rows shape", RECURRING_EXPORT_HEAD.length===14
 &&sheet15.length===4&&sheet15.every(r=>r.length===RECURRING_EXPORT_HEAD.length)
 &&sheet15[0][0].includes("Template")&&sheet15[2][0].includes("Draft")
 &&sheet15[2][4]==="posted"&&sheet15[2][11]==="JE-900");



const cur16=defaultCurrencies();
assert("preset currencies egp base", cur16.map(c=>c.code).join(",")==="EGP,USD,EUR,SAR"
 &&cur16[0].base&&cur16[0].active&&cur16.every(c=>c.active));
assert("validate currency ok duplicate bad",
 validateCurrency({code:"GBP",name:"Pound"},cur16).length===0
 &&validateCurrency({code:"USD",name:"x"},cur16).includes("duplicate")
 &&validateCurrency({code:"US",name:""},cur16).join(",")==="code,name");
assert("validate fx rate ok", validateFxRate(
 {code:"USD",date:"2026-12-01",rate:50,source:"bank",enteredBy:"A"},cur16).length===0);
assert("validate fx rate guards",
 validateFxRate({code:"EGP",date:"2026-12-01",rate:1,source:"x",enteredBy:"A"},cur16).includes("baseCurrency")
 &&validateFxRate({code:"USD",date:"2026-02-30",rate:0,source:"",enteredBy:""},cur16).join(",")==="date,rate,source,enteredBy"
 &&validateFxRate({code:"GBP",date:"2026-12-01",rate:60,source:"x",enteredBy:"A"},cur16).includes("currency"));
const rates16=[{code:"USD",date:"2026-11-18",rate:48,source:"SAMPLE",enteredBy:"SAMPLE"},
 {code:"USD",date:"2026-12-01",rate:50,source:"user",enteredBy:"A"},
 {code:"EUR",date:"2026-11-20",rate:34,source:"SAMPLE",enteredBy:"SAMPLE"}];
assert("latest entered rate asof and none",
 latestFxRate(rates16,"USD","2026-11-30")===48&&latestFxRate(rates16,"USD")===50
 &&latestFxRate(rates16,"SAR")===null&&latestFxRate(rates16,"EGP")===1
 &&latestFxRateEntry(rates16,"EUR").date==="2026-11-20");
const fxLines16=[{item:"i1",description:"x",qty:10,unit:"pc",convFactor:1,stockQty:10,
 price:20,discount:10,taxRate:14,account:"4010"}];
const fxTot16=fxDocTotals(fxLines16,48);
assert("fx lines scaled price discount tax rate unchanged",
 fxTot16.totalFx===216.6&&fxTot16.total===10396.8&&fxTot16.lines[0].price===960
 &&fxTot16.lines[0].priceFx===20&&fxTot16.lines[0].discount===480
 &&fxTot16.lines[0].discountFx===10&&fxTot16.lines[0].taxRate===14
 &&fxTot16.lines[0].stockQty===10);
const docFx16={id:"INV-1003",state:"posted",currency:"USD",fxRate:48,total:72000,
 paid:24000,returned:4800,totalFx:1500,paidFx:500,returnedFx:100,earlyDiscountFx:0,fxRevalAdj:6000};
assert("open fx and carrying includes reval adj",
 docOpenFx(docFx16)===900&&docOpen(docFx16)===49200&&isForeignDoc(docFx16)
 &&docCurrency({})==="EGP"&&!isForeignDoc({currency:"EGP"}));
const invFx16={id:"INV-FX",state:"posted",branch:"b3",currency:"USD",fxRate:48,
 total:72000,paid:0,returned:0,totalFx:1500,paidFx:0,returnedFx:0,fxRevalAdj:0};
const settleGain=fxSettlementPlan("customer",invFx16,500,50,"1020");
assert("settlement customer gain balanced",
 settleGain.ok&&settleGain.carrying===24000&&settleGain.cashEgp===25000
 &&settleGain.gainLoss===1000&&settleGain.balanced
 &&settleGain.lines.some(l=>l[0]==="4030"&&l[2]===1000)
 &&settleGain.lines.some(l=>l[0]==="1030"&&l[1]===0&&l[2]===24000));
const settleLoss=fxSettlementPlan("customer",invFx16,500,46,"1010");
assert("settlement customer loss to 5090",
 settleLoss.cashEgp===23000&&settleLoss.gainLoss===-1000&&settleLoss.balanced
 &&settleLoss.lines.some(l=>l[0]==="5090"&&l[1]===1000));
const billFx16={id:"BILL-FX",state:"posted",branch:"b2",currency:"EUR",fxRate:34,
 total:34000,paid:0,returned:0,totalFx:1000,paidFx:0,returnedFx:0,fxRevalAdj:0};
const settleSupGain=fxSettlementPlan("supplier",billFx16,400,32,"1020");
assert("settlement supplier gain balanced",
 settleSupGain.carrying===13600&&settleSupGain.cashEgp===12800
 &&settleSupGain.gainLoss===800&&settleSupGain.balanced
 &&settleSupGain.lines.some(l=>l[0]==="2010"&&l[1]===13600)
 &&settleSupGain.lines.some(l=>l[0]==="4030"&&l[2]===800));
const settleSupLoss=fxSettlementPlan("supplier",billFx16,400,36,"1020");
assert("settlement supplier loss to 5090",
 settleSupLoss.cashEgp===14400&&settleSupLoss.gainLoss===-800
 &&settleSupLoss.lines.some(l=>l[0]==="5090"&&l[1]===800));
assert("settlement guards amount rate egp draft",
 fxSettlementPlan("customer",invFx16,1500.01,50,"1020").errors.includes("amountAboveOpen")
 &&fxSettlementPlan("customer",invFx16,10,0,"1020").errors.includes("rate")
 &&fxSettlementPlan("customer",{...invFx16,currency:"EGP"},10,1,"1020").errors.includes("notForeign")
 &&fxSettlementPlan("customer",{...invFx16,state:"draft"},10,50,"1020").errors.includes("notPosted"));
const invApply16=JSON.parse(JSON.stringify(invFx16));
applyFxSettlement(invApply16,settleGain);
assert("apply settlement updates paid and paidFx",
 invApply16.paid===24000&&invApply16.paidFx===500&&docOpen(invApply16)===48000
 &&docOpenFx(invApply16)===1000);
const invFull16={...invFx16,paid:48000,paidFx:1000,fxRevalAdj:2000};
const settleFull=fxSettlementPlan("customer",invFull16,500,50,"1020");
applyFxSettlement(invFull16,settleFull);
assert("full settlement carrying exact with reval adj closes doc",
 settleFull.carrying===26000&&settleFull.gainLoss===-1000
 &&docOpen(invFull16)===0&&docOpenFx(invFull16)===0);
const revalInv16={id:"INV-R",state:"posted",branch:"b1",currency:"USD",fxRate:48,
 total:48000,paid:0,returned:0,totalFx:1000,paidFx:0,returnedFx:0,fxRevalAdj:0};
const revalBill16={id:"BILL-R",state:"posted",branch:"b1",currency:"USD",fxRate:48,
 total:24000,paid:0,returned:0,totalFx:500,paidFx:0,returnedFx:0,fxRevalAdj:0};
const pv16=fxRevaluationPreview([revalInv16],[revalBill16],"USD",50,"2026-12",[]);
assert("revaluation preview diffs pl balanced",
 pv16.rows.length===2&&pv16.arDiff===2000&&pv16.apDiff===1000
 &&pv16.totalDiff===3000&&pv16.plImpact===1000&&pv16.balanced
 &&pv16.debit===3000&&pv16.credit===3000&&pv16.date==="2026-12-31"
 &&pv16.rows[0].openFx===1000&&pv16.rows[0].carrying===48000&&pv16.rows[0].revalued===50000);
const pvDown16=fxRevaluationPreview([revalInv16],[revalBill16],"USD",46,"2026-12",[]);
assert("revaluation down pl loss balanced",
 pvDown16.arDiff===-2000&&pvDown16.apDiff===-1000&&pvDown16.plImpact===-1000
 &&pvDown16.balanced&&pvDown16.lines.some(l=>l[0]==="5090"&&l[1]===2000)
 &&pvDown16.lines.some(l=>l[0]==="4030"&&l[2]===1000));
assert("revaluation validate preparer approver duplicate zero",
 validateFxRevaluation(pv16,"Preparer A","preparer a").includes("sameAsPreparer")
 &&validateFxRevaluation(pv16,"","").join(",")==="preparer,approver"
 &&validateFxRevaluation(pv16,"A","B").length===0
 &&fxRevaluationPreview([revalInv16],[],"USD",50,"2026-12",
   [{currency:"USD",month:"2026-12",status:"posted"}]).errors.includes("duplicate")
 &&validateFxRevaluation(fxRevaluationPreview([revalInv16],[revalBill16],"USD",48,"2026-12",[]),
   "A","B").includes("zeroDiff"));
applyFxRevaluation([revalInv16],[revalBill16],pv16);
assert("apply revaluation adj in doc open",
 revalInv16.fxRevalAdj===2000&&docOpen(revalInv16)===50000
 &&revalBill16.fxRevalAdj===1000&&docOpen(revalBill16)===25000);
const expInv16={id:"INV-E",state:"posted",currency:"USD",total:48000,paid:0,returned:0,
 totalFx:1000,paidFx:0,returnedFx:0,fxRevalAdj:0};
const expBill16={id:"BILL-E",state:"posted",currency:"USD",total:24000,paid:0,returned:0,
 totalFx:500,paidFx:0,returnedFx:0,fxRevalAdj:0};
const exposure16=fxExposure([expInv16],[expBill16],rates16,cur16);
const expUsd=exposure16.find(x=>x.currency==="USD");
const expSar=exposure16.find(x=>x.currency==="SAR");
assert("exposure ar ap net latest unrealized",
 expUsd.arFx===1000&&expUsd.arCarrying===48000&&expUsd.apFx===500
 &&expUsd.apCarrying===24000&&expUsd.netFx===500&&expUsd.latestRate===50
 &&expUsd.netValue===25000&&expUsd.unrealizedDiff===1000);
assert("exposure no entered rate stays null",
 expSar.latestRate===null&&expSar.netValue===null&&expSar.unrealizedDiff===null);
const mig16=migratePhase16({accounts:[],seq:{},
 invoices:[{id:"INV-1",state:"posted",total:1000,paid:400,returned:100}],bills:[]});
assert("phase16 migration defaults preset no rates egp docs",
 mig16.phase16&&mig16.currencies.length===4&&mig16.fxRates.length===0
 &&mig16.fxRevaluations.length===0&&mig16.seq.fxRate===1&&mig16.seq.fxReval===1
 &&mig16.accounts.some(a=>a.code==="4030"&&a.type==="income")
 &&mig16.accounts.some(a=>a.code==="5090"&&a.type==="expense")
 &&mig16.invoices[0].currency==="EGP"&&mig16.invoices[0].fxRate===1
 &&mig16.invoices[0].totalFx===1000&&mig16.invoices[0].paidFx===400
 &&mig16.invoices[0].returnedFx===100&&mig16.invoices[0].fxRevalAdj===0);
const migKeep16=migratePhase16({
 accounts:[{code:"4030",name:"رسوم إعادة تخزين مرتجعات",type:"income"},
  {code:"5090",name:"مصروف إصلاح مرتجعات",type:"expense"}],
 seq:{fxRate:9,fxReval:9},currencies:[{code:"USD",name:"dollar",symbol:"$",active:true}],
 fxRates:[{id:"FXR-1",code:"USD",date:"2026-11-18",rate:48,source:"SAMPLE",enteredBy:"SAMPLE"},
  {code:"USD",date:"2026-11-19",rate:0,source:"bad",enteredBy:"x"},
  {code:"EGP",date:"2026-11-19",rate:1,source:"bad",enteredBy:"x"}],
 invoices:[{id:"INV-1003",state:"posted",currency:"USD",fxRate:48,total:72000,paid:24000,returned:0,totalFx:1500}],
 bills:[]});
assert("phase16 migration preserves foreign drops invalid rates renames shared accounts",
 migKeep16.currencies[0].code==="EGP"&&migKeep16.currencies.length===2
 &&migKeep16.fxRates.length===1&&migKeep16.invoices[0].paidFx===500
 &&migKeep16.accounts[0].name.includes("مكاسب فروق عملة")
 &&migKeep16.accounts[1].name.includes("خسائر فروق عملة")
 &&migKeep16.seq.fxRate===9);
const migChain16=migratePhase15({accounts:[],branches:[],seq:{},journal:oldJournal});
assert("v15 workspace migrates to v16 data untouched",
 migChain16.phase15&&migChain16.phase16&&migChain16.currencies.length===4
 &&migChain16.fxRates.length===0&&migChain16.journal===oldJournal);
const sheet16=fxSheetRows(cur16,rates16,[expInv16],[expBill16],
 [{id:"FXV-1",currency:"USD",month:"2026-12",closingRate:50,preparer:"A",approver:"B",
   status:"posted",journalId:"JE-9",totalDiff:3000,plImpact:1000,
   lines:[{docId:"INV-E",kind:"customer",openFx:1000,carrying:48000,revalued:50000,diff:2000}]}]);
assert("fx export rows shape and kinds",
 FX_EXPORT_HEAD.length===15&&sheet16.every(r=>r.length===FX_EXPORT_HEAD.length)
 &&sheet16.some(r=>r[0].includes("Currency"))&&sheet16.some(r=>r[0].includes("Rate"))
 &&sheet16.some(r=>r[0].includes("OpenDoc"))&&sheet16.some(r=>r[0].includes("Exposure"))
 &&sheet16.some(r=>r[0].includes("Revaluation"))&&sheet16.some(r=>r[0].includes("RevalLine")));
const stmtFx16=buildStatement(
 [{id:"INV-FX",date:"2026-11-18",total:72000,journalIds:["JE-1"]}],
 [{id:"PAY-FX",date:"2026-12-15",amount:25000,unallocated:0,journalId:"JE-2",
   allocations:[{docId:"INV-FX",amount:24000}],fxSettlement:true,amountFx:500,currency:"USD"}],
 [],"","");
assert("statement fx settlement credits carrying not cash", stmtFx16.closing===48000);


const acc17=[{code:"4010",name:"Sales",type:"income"},{code:"5010",name:"COGS",type:"expense"},
 {code:"5030",name:"Rent",type:"expense"},{code:"5060",name:"Other",type:"expense"}];
const br17=[{id:"b1",name:"Main"},{id:"b2",name:"Second"}];
const dims17={channels:[{id:"ch1",name:"Retail"},{id:"ch2",name:"Wholesale"}],
 projects:[{id:"pr1",name:"Main project"}],
 costCenters:[{id:"cc1",name:"Ops"},{id:"cc2",name:"Admin"},{id:"cc3",name:"Sales"}]};
const j17=[
 {date:"2026-11-10",branch:"b1",lines:[
  {acc:"4010",debit:0,credit:800,dims:{channel:"ch1",project:"pr1",costCenter:"cc3"}},
  {acc:"5010",debit:400,credit:0,dims:{channel:"ch1",project:"pr1",costCenter:"cc1"}}]},
 {date:"2026-12-10",branch:"b1",lines:[
  {acc:"4010",debit:0,credit:1000,dims:{channel:"ch1",project:"pr1",costCenter:"cc3"}},
  {acc:"5010",debit:600,credit:0,dims:{channel:"ch1",project:"pr1",costCenter:"cc1"}},
  {acc:"5030",debit:200,credit:0,dims:{channel:"",project:"pr1",costCenter:"cc2"}},
  {acc:"5060",debit:50,credit:0,dims:{}}]},
 {date:"2026-12-12",branch:"b2",lines:[
  {acc:"4010",debit:0,credit:500,dims:{channel:"ch2",project:"pr1",costCenter:"cc3"}},
  {acc:"5010",debit:100,credit:0,dims:{channel:"ch2",project:"pr1",costCenter:"cc1"}}]}];
const repCc=dimensionPLReport(j17,acc17,"costCenter","2026-12",br17,dims17);
assert("phase17 dim PL sums to total zero diff incl unassigned",
 repCc.totals.income===1500&&repCc.totals.expense===950&&repCc.totals.net===550
 &&repCc.diffNet===0&&repCc.rows.find(r=>r.id==="").net===-50
 &&repCc.rows.find(r=>r.id==="").unassigned===true);
assert("phase17 margin and share math",
 repCc.rows.find(r=>r.id==="cc3").marginPct===100
 &&repCc.rows.find(r=>r.id==="cc3").incomeSharePct===100
 &&repCc.rows.find(r=>r.id==="cc1").expenseSharePct===73.68
 &&repCc.totals.marginPct===36.67);
const repCh=dimensionPLReport(j17,acc17,"channel","2026-12",br17,dims17);
assert("phase17 channel margin share untagged",
 repCh.rows.find(r=>r.id==="ch1").net===400
 &&repCh.rows.find(r=>r.id==="ch1").marginPct===40
 &&repCh.rows.find(r=>r.id==="ch1").incomeSharePct===66.67
 &&repCh.rows.find(r=>r.id==="").expense===250&&repCh.diffNet===0);
const repBr=dimensionPLReport(j17,acc17,"branch","2026-12",br17,dims17);
assert("phase17 branch report zero diff",
 repBr.rows.find(r=>r.id==="b1").net===150
 &&repBr.rows.find(r=>r.id==="b2").net===400&&repBr.diffNet===0);
const ytd17=dimensionPLYtd(j17,acc17,"costCenter","2026-12",br17,dims17);
assert("phase17 YTD report zero diff",
 ytd17.totals.income===2300&&ytd17.totals.expense===1350&&ytd17.diffNet===0
 &&ytd17.rows.find(r=>r.id==="cc1").expense===1100);
const db17=[];
const up1=upsertDimBudget(db17,{id:"DBUD-1",month:"2026-12",kind:"costCenter",
 valueId:"cc1",incomeBudget:0,expenseBudget:500,note:"SAMPLE"});
const up2=upsertDimBudget(db17,{id:"DBUD-2",month:"2026-12",kind:"costCenter",
 valueId:"cc1",incomeBudget:0,expenseBudget:650,note:"SAMPLE"});
assert("phase17 dim budget upsert no duplicate",
 up1.created&&!up2.created&&db17.length===1&&db17[0].expenseBudget===650
 &&db17[0].id==="DBUD-1");
upsertDimBudget(db17,{id:"DBUD-3",month:"2026-12",kind:"channel",valueId:"ch1",
 incomeBudget:900,expenseBudget:700,note:"SAMPLE"});
upsertDimBudget(db17,{id:"DBUD-4",month:"2026-12",kind:"costCenter",valueId:"",
 incomeBudget:0,expenseBudget:40,note:"SAMPLE"});
assert("phase17 validate dim budget",
 validateDimBudget({month:"2026-12",kind:"project",valueId:"pr1",
  incomeBudget:1,expenseBudget:1},dims17,br17).length===0
 &&validateDimBudget({month:"2026-13",kind:"nope",valueId:"zz",
  incomeBudget:-1,expenseBudget:0},dims17,br17).length>=3);
const dbRows=dimBudgetRows(db17,j17,acc17,br17,dims17,"2026-12",10);
const cc1Row=dbRows.find(r=>r.kind==="costCenter"&&r.valueId==="cc1");
const ch1Row=dbRows.find(r=>r.kind==="channel"&&r.valueId==="ch1");
const unRow=dbRows.find(r=>r.kind==="costCenter"&&r.valueId==="");
assert("phase17 expense over budget unfavorable alert",
 cc1Row.expenseActual===700&&cc1Row.expenseVariance===50
 &&cc1Row.expenseStatus==="unfavorable"&&cc1Row.expenseFavorable===false
 &&cc1Row.alert&&cc1Row.alertReasons.includes("exceeded"));
assert("phase17 income over budget favorable alert threshold",
 ch1Row.incomeActual===1000&&ch1Row.incomeVariance===100
 &&ch1Row.incomeVariancePct===11.11&&ch1Row.incomeStatus==="favorable"
 &&ch1Row.alert&&ch1Row.alertReasons.includes("incomePct")
 &&ch1Row.expenseStatus==="favorable");
assert("phase17 unassigned budget actual live",
 unRow.expenseActual===50&&unRow.expenseVariance===10&&unRow.alert);
assert("phase17 alert threshold respected",
 dimBudgetRows([{id:"X",month:"2026-12",kind:"channel",valueId:"ch1",
  incomeBudget:950,expenseBudget:620}],j17,acc17,br17,dims17,"2026-12",10)[0].alert===false);
assert("phase17 remove dim budget",
 removeDimBudget(db17,"DBUD-3")&&db17.length===2&&!removeDimBudget(db17,"nope"));
const top17=dimTopExpenses(j17,acc17,"costCenter","2026-12",br17,dims17,3);
assert("phase17 top expenses ordering share",
 top17[0].id==="cc1"&&top17[0].items[0].account==="5010"
 &&top17[0].items[0].amount===700&&top17[0].items[0].sharePct===100
 &&top17.find(v=>v.id==="cc2").items[0].account==="5030"
 &&top17.find(v=>v.id==="").items[0].amount===50);
const topCh=dimTopExpenses(j17,acc17,"channel","2026-12",br17,dims17,2);
assert("phase17 top expenses per channel limit",
 topCh.find(v=>v.id==="").items.length===2
 &&topCh.find(v=>v.id==="").items[0].account==="5030"
 &&topCh.find(v=>v.id==="").items[0].sharePct===80);
const mig17=migratePhase16({accounts:[],seq:{},invoices:[],bills:[]});
assert("phase17 v16 migration empty dimBudgets",
 mig17.phase16&&mig17.phase17&&Array.isArray(mig17.dimBudgets)
 &&mig17.dimBudgets.length===0&&mig17.seq.dimBudget===1);
const mig17b=migratePhase17({seq:{},dimBudgets:[
 {id:"A",month:"2026-12",kind:"costCenter",valueId:"cc1",incomeBudget:10,expenseBudget:20},
 {id:"B",month:"2026-12",kind:"costCenter",valueId:"cc1",incomeBudget:5,expenseBudget:5},
 {id:"C",month:"bad",kind:"costCenter",valueId:"cc1",incomeBudget:1,expenseBudget:1},
 {id:"D",month:"2026-12",kind:"nope",valueId:"x",incomeBudget:1,expenseBudget:1}]});
assert("phase17 migration dedupes and drops invalid",
 mig17b.dimBudgets.length===1&&mig17b.dimBudgets[0].incomeBudget===15
 &&mig17b.dimBudgets[0].expenseBudget===25&&mig17b.phase17);
const plSheet17=dimPLSheetRows(j17,acc17,br17,dims17,"2026-12");
const budSheet17=dimBudgetSheetRows(db17,j17,acc17,br17,dims17,"2026-12",10);
assert("phase17 export sheet rows shape both sheets",
 DIM_PL_EXPORT_HEAD.length===14&&plSheet17.length>0
 &&plSheet17.every(r=>r.length===DIM_PL_EXPORT_HEAD.length)
 &&plSheet17.some(r=>String(r[0]).includes("TopExpense"))
 &&plSheet17.some(r=>String(r[1]).includes("ytd"))
 &&DIM_BUDGET_EXPORT_HEAD.length===17&&budSheet17.length===2
 &&budSheet17.every(r=>r.length===DIM_BUDGET_EXPORT_HEAD.length));

const acc18=[{code:"4010",name:"Sales",type:"income"},
 {code:"5010",name:"COGS",type:"expense"},{code:"5030",name:"Rent",type:"expense"}];
const br18=[{id:"b1",name:"Main"},{id:"b2",name:"Second"}];
const dims18={channels:[{id:"ch1",name:"Retail"}],projects:[{id:"pr1",name:"Main project"}],
 costCenters:[{id:"cc1",name:"Operations"},{id:"cc2",name:"Admin"}]};
const je18=(date,branch,lines)=>({id:"JE-"+date+branch+Math.random(),date,branch,
 lines:lines.map(l=>({acc:l[0],debit:l[1]||0,credit:l[2]||0,branch,
  dims:l[3]||{channel:"",project:"",costCenter:""}}))});
const j18=[
 je18("2026-11-10","b1",[["4010",0,1000,{channel:"ch1",project:"pr1",costCenter:"cc2"}],
  ["5010",600,0,{channel:"ch1",project:"pr1",costCenter:"cc1"}],
  ["5030",300,0,{channel:"",project:"pr1",costCenter:"cc2"}]]),
 je18("2026-12-10","b1",[["4010",0,1200,{channel:"ch1",project:"pr1",costCenter:"cc2"}],
  ["5010",700,0,{channel:"ch1",project:"pr1",costCenter:"cc1"}],
  ["5030",300,0,{channel:"",project:"pr1",costCenter:"cc2"}]]),
 je18("2026-12-11","b2",[["4010",0,500,{channel:"ch1",project:"pr1",costCenter:"cc2"}],
  ["5010",200,0,{channel:"ch1",project:"pr1",costCenter:"cc1"}]])];
const db18=[
 {id:"D1",month:"2026-11",kind:"costCenter",valueId:"cc1",incomeBudget:0,expenseBudget:650,note:""},
 {id:"D2",month:"2026-12",kind:"costCenter",valueId:"cc1",incomeBudget:0,expenseBudget:650,note:""},
 {id:"D3",month:"2026-11",kind:"channel",valueId:"ch1",incomeBudget:900,expenseBudget:0,note:""},
 {id:"D4",month:"2026-12",kind:"channel",valueId:"ch1",incomeBudget:1100,expenseBudget:0,note:""}];
const ytdNov=dimBudgetYtd(db18,j18,acc18,br18,dims18,"2026-11",10,"all");
const cc1Nov=ytdNov.rows.find(r=>r.kind==="costCenter"&&r.valueId==="cc1");
const ch1Nov=ytdNov.rows.find(r=>r.kind==="channel"&&r.valueId==="ch1");
assert("phase18 ytd elapsed remaining",ytdNov.elapsedMonths===11&&ytdNov.remainingMonths===1);
assert("phase18 ytd expense budget actual variance",
 cc1Nov.ytdExpenseBudget===650&&cc1Nov.ytdExpenseActual===600
 &&cc1Nov.expenseVariance===-50&&cc1Nov.expenseVariancePct===-7.69
 &&cc1Nov.expenseStatus==="favorable"&&!cc1Nov.alert);
assert("phase18 ytd full year and forecast",
 cc1Nov.fullYearExpenseBudget===1300&&cc1Nov.expenseForecast===1250
 &&cc1Nov.remainingExpenseBudget===650);
assert("phase18 ytd run rate",cc1Nov.expenseRunRate===654.55);
assert("phase18 ytd income favorable alert threshold",
 ch1Nov.ytdIncomeBudget===900&&ch1Nov.ytdIncomeActual===1000
 &&ch1Nov.incomeVariance===100&&ch1Nov.incomeVariancePct===11.11
 &&ch1Nov.incomeStatus==="favorable"&&ch1Nov.alert
 &&ch1Nov.alertReasons.includes("incomePct")
 &&ch1Nov.fullYearIncomeBudget===2000&&ch1Nov.incomeForecast===2100);
const ytdDec=dimBudgetYtd(db18,j18,acc18,br18,dims18,"2026-12",10,"all");
const cc1Dec=ytdDec.rows.find(r=>r.kind==="costCenter"&&r.valueId==="cc1");
assert("phase18 ytd december forecast equals actual",
 ytdDec.remainingMonths===0&&cc1Dec.ytdExpenseBudget===1300
 &&cc1Dec.ytdExpenseActual===1500&&cc1Dec.expenseVariance===200
 &&cc1Dec.expenseStatus==="unfavorable"&&cc1Dec.alert
 &&cc1Dec.alertReasons.includes("exceeded")&&cc1Dec.expenseForecast===1500);
assert("phase18 ytd actual-only value appears",
 ytdDec.rows.some(r=>r.kind==="costCenter"&&r.valueId==="cc2"
  &&r.ytdExpenseBudget===0&&r.ytdExpenseActual===600
  &&r.expenseVariancePct===null));
assert("phase18 ytd totals per kind only",
 ytdDec.totalsByKind.costCenter.ytdExpenseActual===2100
 &&ytdDec.totalsByKind.channel.ytdIncomeActual===2700
 &&ytdDec.totalsByKind.branch.ytdIncomeActual===2700);
const ytdB2=dimBudgetYtd(db18,j18,acc18,br18,dims18,"2026-12",10,"b2");
assert("phase18 branch filter actuals only",
 ytdB2.rows.find(r=>r.kind==="channel"&&r.valueId==="ch1").ytdIncomeActual===500
 &&ytdB2.rows.find(r=>r.kind==="costCenter"&&r.valueId==="cc1").ytdExpenseBudget===1300);
assert("phase18 dim journal branch filter",
 dimJournalForBranch(j18,"b2").length===1
 &&dimJournalForBranch(j18,"all").length===3);
const dbCopy=db18.map(b=>({...b}));let seq18=100;
const cp1=copyDimBudgetMonth(dbCopy,"2026-11","2026-12",()=>"DBUD-"+(seq18++));
assert("phase18 copy month overwrites no duplicates",
 cp1.copied===2&&cp1.created===0&&cp1.updated===2&&dbCopy.length===4
 &&dbCopy.find(b=>b.month==="2026-12"&&b.valueId==="cc1").expenseBudget===650
 &&dbCopy.find(b=>b.month==="2026-12"&&b.valueId==="ch1").incomeBudget===900);
const cp2=copyDimBudgetMonth(dbCopy,"2026-11","2027-01",()=>"DBUD-"+(seq18++));
assert("phase18 copy month creates target",
 cp2.copied===2&&cp2.created===2&&dbCopy.length===6
 &&dbCopy.filter(b=>b.month==="2027-01").length===2);
const dbBulk=[];let seqB=1;
const bf1=fillDimBudgetYear(dbBulk,{kind:"costCenter",valueId:"cc2",year:"2027",
 incomeBudget:100,expenseBudget:300,note:"SAMPLE"},()=>"DBUD-"+(seqB++));
const bf2=fillDimBudgetYear(dbBulk,{kind:"costCenter",valueId:"cc2",year:"2027",
 incomeBudget:120,expenseBudget:320,note:""},()=>"DBUD-"+(seqB++));
assert("phase18 bulk fill 12 then update no duplicates",
 bf1.created===12&&bf1.total===12&&bf2.created===0&&bf2.updated===12
 &&dbBulk.length===12&&dbBulk.every(b=>b.incomeBudget===120&&b.expenseBudget===320)
 &&dbBulk[0].month==="2027-01"&&dbBulk[11].month==="2027-12");
const views18=[];
const v1=upsertDimReportView(views18,{id:"DVIEW-1",name:"CC YTD",kind:"costCenter",
 mode:"ytd",month:"2026-12",branch:"all",threshold:10});
const v2=upsertDimReportView(views18,{id:"DVIEW-2",name:"cc ytd",kind:"channel",
 mode:"month",month:"2026-11",branch:"b1",threshold:15});
assert("phase18 saved view upsert by name",
 v1.created&&!v2.created&&views18.length===1&&views18[0].id==="DVIEW-1"
 &&views18[0].kind==="channel"&&views18[0].threshold===15);
assert("phase18 saved view apply round trip",
 JSON.stringify(applyDimReportView(views18[0]))
 ===JSON.stringify({kind:"channel",mode:"month",month:"2026-11",branch:"b1",threshold:15}));
assert("phase18 saved view validate",
 validateDimReportView({name:"",kind:"nope",mode:"x",month:"bad",branch:"zz",
  threshold:-1},br18).length===6
 &&validateDimReportView(views18[0],br18).length===0);
assert("phase18 saved view delete",
 removeDimReportView(views18,"DVIEW-1")&&views18.length===0
 &&!removeDimReportView(views18,"DVIEW-1"));
const mig18=migratePhase17({seq:{},dimBudgets:[
 {id:"A",month:"2026-12",kind:"costCenter",valueId:"cc1",incomeBudget:0,expenseBudget:20}]});
assert("phase18 v17 migration defaults empty views",
 mig18.phase17&&mig18.phase18&&Array.isArray(mig18.dimReportViews)
 &&mig18.dimReportViews.length===0&&mig18.dimCurrentView===null
 &&mig18.dimBudgets.length===1&&mig18.seq.dimView===1);
const mig18b=migratePhase18({seq:{},dimReportViews:[
 {id:"V1",name:"Keep",kind:"channel",mode:"month",month:"2026-12",branch:"all",threshold:15},
 {id:"V2",name:"keep",kind:"project",mode:"ytd",month:"2026-11",branch:"b1",threshold:5},
 {id:"V3",name:"",kind:"channel",mode:"month",month:"2026-12",branch:"all",threshold:10},
 {id:"V4",name:"Bad kind",kind:"nope",mode:"month",month:"2026-12",branch:"all",threshold:10}],
 dimCurrentView:{kind:"costCenter",mode:"ytd",month:"2026-12",branch:"all",threshold:12}});
assert("phase18 migration dedupes drops invalid keeps current",
 mig18b.dimReportViews.length===1&&mig18b.dimReportViews[0].kind==="project"
 &&mig18b.dimCurrentView.kind==="costCenter"&&mig18b.dimCurrentView.threshold===12
 &&mig18b.phase18);
const ytdSheet18=dimBudgetYtdSheetRows(db18,j18,acc18,br18,dims18,"2026-12",10,"all");
const viewSheet18=dimReportViewSheetRows(
 [{id:"V1",name:"CC YTD",kind:"costCenter",mode:"ytd",month:"2026-12",branch:"b1",threshold:10}],br18);
assert("phase18 export sheet rows shape",
 DIM_BUDGET_YTD_EXPORT_HEAD.length===24&&ytdSheet18.length>0
 &&ytdSheet18.every(r=>r.length===DIM_BUDGET_YTD_EXPORT_HEAD.length)
 &&ytdSheet18.some(r=>String(r[2]).startsWith("Total"))
 &&DIM_VIEWS_EXPORT_HEAD.length===6&&viewSheet18.length===1
 &&viewSheet18[0].length===6&&viewSheet18[0][4]==="Main");
const pack18=dimPrintPackData(db18,j18,acc18,br18,dims18,"2026-12",10,"all","all");
assert("phase18 print pack data sections zero diff",
 pack18.sections.length===4
 &&pack18.sections.every(s=>Math.abs(s.plMonth.diffNet)<=0.01
  &&Math.abs(s.plYtd.diffNet)<=0.01)
 &&pack18.sections.find(s=>s.kind==="costCenter").budgetYtd.length>=2
 &&pack18.ytdMeta.elapsedMonths===12);
const pack18cc=dimPrintPackData(db18,j18,acc18,br18,dims18,"2026-12",10,"b1","costCenter");
assert("phase18 print pack kind and branch filter",
 pack18cc.sections.length===1&&pack18cc.sections[0].kind==="costCenter"
 &&pack18cc.sections[0].plYtd.totals.income===2200);
/* SAMPLE seed totals: same plan and journal parameters as the Demo seed */
const samplePlan=[["costCenter","cc1",0,240000],["costCenter","cc2",0,120000],
 ["costCenter","cc3",420000,18000],["costCenter","",0,8000],
 ["project","pr1",460000,380000],["project","",0,8000],
 ["channel","ch1",170000,100000],["channel","ch2",150000,85000],
 ["channel","ch3",110000,80000],["branch","b1",190000,190000],
 ["branch","b2",135000,120000],["branch","b3",125000,95000]];
const sampleDb=[];let sSeq=1;
["2026-11","2026-12"].forEach(m=>samplePlan.forEach(([kind,valueId,inc,exp])=>
 sampleDb.push({id:"DBUD-"+(sSeq++),month:m,kind,valueId,incomeBudget:inc,
  expenseBudget:exp,note:"SAMPLE"})));
const accS=[{code:"4010",name:"Sales",type:"income"},
 {code:"5010",name:"COGS",type:"expense"},{code:"5020",name:"Payroll",type:"expense"},
 {code:"5030",name:"Rent",type:"expense"},{code:"5040",name:"Utilities",type:"expense"},
 {code:"5050",name:"Delivery",type:"expense"},{code:"5060",name:"Other",type:"expense"}];
const brS=[{id:"b1",name:"Main"},{id:"b2",name:"Second"},{id:"b3",name:"Third"}];
const dimsS={channels:[{id:"ch1",name:"Retail"},{id:"ch2",name:"Wholesale"},
 {id:"ch3",name:"Online"}],projects:[{id:"pr1",name:"Main project"}],
 costCenters:[{id:"cc1",name:"Operations"},{id:"cc2",name:"Admin"},
 {id:"cc3",name:"Sales and marketing"}]};
const jS=[];
[["2026-11",0.88],["2026-12",1]].forEach(([m,f])=>{
 [["b1",185000,"ch1"],["b2",142000,"ch2"],["b3",118000,"ch3"]].forEach(([b,amt,ch])=>{
  const a=Math.round(amt*f);
  jS.push(je18(m+"-10",b,[["4010",0,a,{channel:ch,project:"pr1",costCenter:"cc3"}],
   ["5010",Math.round(a*0.58),0,{channel:ch,project:"pr1",costCenter:"cc1"}],
   ["5050",Math.round(a*0.045),0,{channel:"ch3",project:"pr1",costCenter:"cc3"}]]))});
 [["b1",22000],["b2",17000],["b3",15000]].forEach(([b,r])=>
  jS.push(je18(m+"-02",b,[["5030",r,0,{channel:"",project:"pr1",costCenter:"cc2"}]])));
 jS.push(je18(m+"-12","b1",[["5040",Math.round(9500*f),0,{channel:"",project:"",costCenter:""}]]));
 jS.push(je18(m+"-28","b1",[["5020",51000,0,{channel:"",project:"pr1",costCenter:"cc2"}]]));
 jS.push(je18(m+"-26","b2",[["5060",Math.round(6200*f),0,{channel:"",project:"pr1",costCenter:"cc2"}]]))});
const sYtd=dimBudgetYtd(sampleDb,jS,accS,brS,dimsS,"2026-12",10,"all");
const sCc1=sYtd.rows.find(r=>r.kind==="costCenter"&&r.valueId==="cc1");
const sPr1=sYtd.rows.find(r=>r.kind==="project"&&r.valueId==="pr1");
assert("phase18 SAMPLE cc1 ytd totals alert",
 sCc1.ytdExpenseBudget===480000&&sCc1.ytdExpenseActual===485228
 &&sCc1.expenseVariance===5228&&sCc1.alert
 &&sCc1.alertReasons.includes("exceeded"));
assert("phase18 SAMPLE project ytd totals",
 sPr1.ytdIncomeBudget===920000&&sPr1.ytdIncomeActual===836600
 &&sPr1.ytdExpenseBudget===760000&&sPr1.ytdExpenseActual===744531
 &&sPr1.ytdNetActual===92069);
assert("phase18 SAMPLE per kind income totals agree",
 sYtd.totalsByKind.branch.ytdIncomeActual===836600
 &&sYtd.totalsByKind.channel.ytdIncomeActual===836600
 &&sYtd.totalsByKind.costCenter.ytdIncomeActual===836600);
const sNov=dimBudgetYtd(sampleDb,jS,accS,brS,dimsS,"2026-11",10,"all");
const sPr1Nov=sNov.rows.find(r=>r.kind==="project"&&r.valueId==="pr1");
assert("phase18 SAMPLE november forecast shows remaining budget",
 sPr1Nov.ytdNetActual===36394&&sPr1Nov.fullYearNetBudget===160000
 &&sPr1Nov.netForecast===116394&&sNov.remainingMonths===1);

/* Phase 19 + plain dates/wording/import fixes */
assert("fmtDate day month year",fmtDate("2026-12-27")==="27/12/2026"
 &&fmtDate("2026-12")==="12/2026"&&fmtMonth("2026-12")==="12/2026"
 &&fmtDate("")==="");
assert("displayDates text only, attributes kept",
 displayDates('<td>2026-12-27</td><input value="2026-12-27">'
  +'<button data-from="2026-12-01">2026-12</button>'
  +'<td>2026-12-29T10:44:11</td>')
 =='<td>27/12/2026</td><input value="2026-12-27">'
  +'<button data-from="2026-12-01">12/2026</button>'
  +'<td>29/12/2026 10:44</td>');
assert("parseDate rejects impossible dates",
 parseDate("31/02/2026")===""&&parseDate("2026-02-31")===""
 &&parseDate("29/02/2024")==="2024-02-29"
 &&parseDate("27/12/2026")==="2026-12-27");
assert("excelDateCell iso only",
 excelDateCell("2026-12-27").date.toISOString().slice(0,10)==="2026-12-27"
 &&excelDateCell("27/12/2026")===null&&excelDateCell(5)===null);
assert("csvCell quoting",csvCell('a,"b"').length===9&&csvCell("x")==="x");
const split19=splitHeaderRows(
 [["ميزان ERP · عنوان"],[""],
  ["رقم القيد","التاريخ","الفرع","البيان","الحساب","مدين","دائن"],
  ["JE-1",46383,"فرع","بيان","4010 — مبيعات",0,100],
  ["الإجمالي Total","","","","",0,100]],
 ["date","ref","account","debit","credit","memo","branch"]);
assert("splitHeaderRows finds headings skips total",
 split19.headerIndex===1&&split19.rows.length===1
 &&split19.headers[1]==="التاريخ");
const salesMap19=mapColumns(
 ["رقم الفاتورة","تاريخ الفاتورة","تاريخ الاستحقاق","حالة السداد","العميل",
  "الفرع","المبلغ قبل الضريبة","الخصم","ضريبة القيمة المضافة",
  "إجمالي الفاتورة","المحصل من العميل","قيمة المرتجع","المبلغ المفتوح",
  "العملة","سعر الصرف"],
 ["date","due","customer","item","qty","price","amount","tax","discount",
  "collected","branch","ref"]);
assert("sales export heads map amount before tax not total, fx not price",
 salesMap19.amount===6&&salesMap19.due===2&&salesMap19.price===-1
 &&salesMap19.collected===10&&salesMap19.ref===0);
const itemsMap19=mapColumns(
 ["كود الصنف","اسم الصنف","الوحدة","الكمية الموجودة","تكلفة الوحدة",
  "قيمة المخزون","أقل كمية للتنبيه"],
 ["code","item","unit","qty","cost","min"]);
assert("inventory export heads map incl alert level",
 itemsMap19.code===0&&itemsMap19.qty===3&&itemsMap19.min===6);
const rep19=dimensionPLReport(jS,accS,"costCenter","2026-12",brS,dimsS);
const cc1Row19=rep19.rows.find(r=>r.id==="cc1");
const drill19=dimDrilldown(jS,accS,brS,dimsS,{kind:"costCenter",
 valueId:"cc1",fromMonth:"2026-12",toMonth:"2026-12",branch:"all",
 expectedIncome:cc1Row19.income,expectedExpense:cc1Row19.expense});
assert("phase19 drill cc1 december ties zero diff",
 drill19.totals.expense===258100&&drill19.totals.income===0
 &&drill19.zeroDiff&&drill19.rows.length===3
 &&drill19.rows.every(x=>x.costCenter==="cc1"&&x.account==="5010"));
const untag19=dimDrilldown(jS,accS,brS,dimsS,{kind:"costCenter",valueId:"",
 fromMonth:"2026-12",toMonth:"2026-12",branch:"all",
 expectedIncome:0,expectedExpense:9500});
assert("phase19 drill untagged bucket",
 untag19.totals.expense===9500&&untag19.zeroDiff
 &&untag19.label.includes("Untagged"));
const accDrill19=dimDrilldown(jS,accS,brS,dimsS,{kind:"channel",
 valueId:"ch3",account:"5050",fromMonth:"2026-12",toMonth:"2026-12",
 branch:"b3",expectedIncome:0,
 expectedExpense:Math.round(118000*0.045)+Math.round(185000*0.045)
  +Math.round(142000*0.045)-Math.round(185000*0.045)
  -Math.round(142000*0.045)});
assert("phase19 drill account within value branch filter",
 accDrill19.rows.length===1&&accDrill19.totals.expense===5310
 &&accDrill19.zeroDiff);
const ytdRep19=dimensionPLYtd(jS,accS,"project","2026-12",brS,dimsS);
const pr1Row19=ytdRep19.rows.find(r=>r.id==="pr1");
const ytdDrill19=dimDrilldown(jS,accS,brS,dimsS,{kind:"project",
 valueId:"pr1",fromMonth:"2026-01",toMonth:"2026-12",branch:"all",
 expectedIncome:pr1Row19.income,expectedExpense:pr1Row19.expense});
assert("phase19 drill ytd ties zero diff",
 ytdDrill19.zeroDiff&&ytdDrill19.totals.income===836600
 &&ytdDrill19.totals.net===92069);
const emptyDrill19=dimDrilldown(jS,accS,brS,dimsS,{kind:"project",
 valueId:"pr1",fromMonth:"2026-01",toMonth:"2026-01",branch:"all",
 expectedIncome:0,expectedExpense:0});
assert("phase19 drill empty scope zero",
 emptyDrill19.rows.length===0&&emptyDrill19.zeroDiff);
const eq19=phaseSplit(120000,"equal");
assert("phase19 phasing equal exact",
 eq19.amounts.length===12&&eq19.amounts.every(a=>a===10000)
 &&eq19.sum===120000&&!eq19.errors.length);
const w19=phaseSplit(100000.01,"weights",
 [5,5,5,5,5,5,10,10,10,10,10,20]);
assert("phase19 phasing weights piastre last month exact",
 w19.sum===100000.01&&w19.amounts[11]===20000.01
 &&w19.amounts[0]===5000);
assert("phase19 phasing weights must total 100",
 phaseSplit(1000,"weights",Array(12).fill(8)).errors
  .some(e=>e.startsWith("weights100:96")));
const tiny19=phaseSplit(0.06,"weights",
 [9,9,9,9,9,9,9,9,9,9,9,1]);
assert("phase19 phasing tiny total never negative exact",
 tiny19.sum===0.06&&tiny19.amounts.every(a=>a>=0));
const accBud19=[{id:"BUD-1",account:"5010",branch:"all",
 month:"2027-01",amount:999,note:"old"}];
const accExist19=accountPhaseExisting(accBud19,"5010","all","2027");
const accApply19=applyAccountPhasing(accBud19,
 {account:"5010",branch:"all",year:"2027",
  amounts:phaseSplit(120000,"equal").amounts,note:"plan"},
 (()=>{let n=2;return()=>"BUD-"+(n++)})());
assert("phase19 account phasing overwrites no duplicates combined kept",
 accExist19.filter(x=>x.amount!==null).length===1
 &&accApply19.created===11&&accApply19.updated===1
 &&accBud19.length===12
 &&budgetForMonth(accBud19,"5010","all","2027-01")===10000
 &&budgetForMonth(accBud19,"5010","b1","2027-01")===0);
const dimBud19=[{id:"DBUD-1",month:"2027-03",kind:"costCenter",
 valueId:"cc1",incomeBudget:1,expenseBudget:2,note:"old"}];
const dimApply19=applyDimPhasing(dimBud19,
 {kind:"costCenter",valueId:"cc1",year:"2027",
  incomeAmounts:phaseSplit(240000,"equal").amounts,
  expenseAmounts:phaseSplit(120000,"weights",
   [5,5,5,5,5,5,10,10,10,10,10,20]).amounts,note:"plan"},
 (()=>{let n=2;return()=>"DBUD-"+(n++)})());
assert("phase19 dim phasing income expense no duplicates",
 dimApply19.created===11&&dimApply19.updated===1&&dimBud19.length===12
 &&dimBud19.find(b=>b.month==="2027-12").expenseBudget===24000
 &&dimBud19.reduce((s,b)=>s+b.incomeBudget,0)===240000);
const mig19=migratePhase19({accounts:[{code:"2060",
 name:"مستلم غير مفوتر",type:"liab"}],dimDrill:{kind:"bad"}});
assert("phase19 migration defaults rename drops invalid drill",
 mig19.phase19&&mig19.dimDrill===null
 &&mig19.accounts[0].name==="بضاعة مستلمة ولم تصل فاتورتها بعد");
const mig19b=migratePhase19({accounts:[],dimDrill:{kind:"channel",
 valueId:"ch3",account:"5050",fromMonth:"2026-12",toMonth:"2026-12",
 branch:"all",expectedIncome:0,expectedExpense:10}});
assert("phase19 migration keeps valid drill",
 mig19b.dimDrill.valueId==="ch3"&&mig19b.dimDrill.account==="5050");
const drillSheet19=dimDrillSheetRows(jS,accS,brS,dimsS,"2026-12","all");
const sub19=drillSheet19.filter(r=>String(r[0]).startsWith("Subtotal"));
assert("phase19 drill sheet subtotal diffs all zero",
 sub19.length>0&&sub19.every(r=>r[18]===0&&r[19]===0&&r[20]===0)
 &&drillSheet19.some(r=>String(r[0]).startsWith("Line")));
const phaseSheet19=budgetPhasingSheetRows(accBud19,dimBud19,accS,brS,dimsS);
assert("phase19 phasing sheet year totals",
 phaseSheet19.length===3
 &&phaseSheet19[0][16]===120000
 &&phaseSheet19.some(r=>r[16]===240000)
 &&phaseSheet19.some(r=>r[16]===120000));
/* REAL round trip: exported Journal sheet shape (title row, Arabic heads,
   DMY text + ISO text + Excel serial date cells, total row) -> re-import */
const rtSheet19=[["ميزان ERP · القيود · 27/12/2026"],[],
 ["رقم القيد","التاريخ","الفرع","البيان","الحساب","مدين","دائن"],
 ["JE-1","01/12/2026","الفرع الرئيسي","بيع SAMPLE","1030 — عملاء",5000,0],
 ["JE-1","2026-12-01","الفرع الرئيسي","بيع SAMPLE","4010 — مبيعات",0,5000],
 ["JE-2",46383,"الفرع الرئيسي","تحصيل SAMPLE","1020 — بنك",3000,0],
 ["JE-2",46383,"الفرع الرئيسي","تحصيل SAMPLE","1030 — عملاء",0,3000],
 ["الإجمالي Total","","","","",8000,8000]];
const rtSplit19=splitHeaderRows(rtSheet19,["date","ref","account","debit","credit","memo","branch"]);
const rtMap19=mapColumns(rtSplit19.headers,["date","ref","account","debit","credit","memo","branch"]);
const rtRows19=rtSplit19.rows.map(r=>({ref:String(r[rtMap19.ref]||""),
 date:parseDate(r[rtMap19.date]),memo:String(r[rtMap19.memo]||""),
 branch:String(r[rtMap19.branch]||""),account:String(r[rtMap19.account]||""),
 debit:num(r[rtMap19.debit]),credit:num(r[rtMap19.credit])}));
const rtGroups19=groupJournal(rtRows19);
const rtDebit19=rtRows19.reduce((s,r)=>s+r.debit,0);
const rtCredit19=rtRows19.reduce((s,r)=>s+r.credit,0);
assert("round trip journal export re-import totals equal",
 rtSplit19.rows.length===4&&rtGroups19.length===2
 &&rtGroups19.every(g=>g.balanced)
 &&rtDebit19===8000&&rtCredit19===8000
 &&rtRows19[0].date==="2026-12-01"&&rtRows19[2].date==="2026-12-27");
console.log("ROUNDTRIP mizan journal rows="+rtRows19.length
 +" debitBefore=8000 debitAfter="+rtDebit19+" creditAfter="+rtCredit19);
assert("invalid import date rejected not today",
 parseDate("31/02/2026")===""&&parseDate("2026-13-01")==="");
/* Phase 20 journal correction, reversal, controls, chain, migration */
const jeAcc20=[{code:"1010"},{code:"1020"},{code:"2050"},{code:"5060"}];
const jeBr20=[{id:"b1",name:"Main"},{id:"b2",name:"Branch 2"}];
const jeDims20={channels:[],projects:[{id:"pr1"}],costCenters:[{id:"cc2"}]};
const jeDraft20={date:"2026-12-28",branch:"b1",memo:"Accrual SAMPLE",
 ref:"DOC-1",createdBy:"Maker",lines:[
  {acc:"5060",debit:3500.25,credit:0,dims:{project:"pr1",costCenter:"cc2"}},
  {acc:"2050",debit:0,credit:3500.25,dims:{project:"pr1",costCenter:"cc2"}}]};
const jeCtx20={accounts:jeAcc20,branches:jeBr20,dimensions:jeDims20,
 controls:{approvalAbove:100000,requireRefAbove:50000,blockFuture:true,
  requireMemo:true},locks:[],today:"2027-01-01",forPost:true};
assert("phase20 balanced draft passes posting controls",
 validateJournalDraft(jeDraft20,jeCtx20).length===0
 &&journalTotals(jeDraft20.lines).diff===0);
assert("phase20 unbalanced both sides negative unknown blocked",
 validateJournalDraft({...jeDraft20,lines:[
  {acc:"9999",debit:100,credit:50},{acc:"2050",debit:-1,credit:0}]},
  jeCtx20).join(",").includes("account")
 &&validateJournalDraft({...jeDraft20,lines:[
  {acc:"5060",debit:100,credit:50},{acc:"2050",debit:0,credit:50}]},
  jeCtx20).includes("bothSides")
 &&validateJournalDraft({...jeDraft20,lines:[
  {acc:"5060",debit:-5,credit:0},{acc:"2050",debit:0,credit:5}]},
  jeCtx20).includes("negative"));
assert("phase20 locked future ref controls",
 validateJournalDraft(jeDraft20,{...jeCtx20,
  locks:[{month:"2026-12",active:true}]}).includes("locked")
 &&validateJournalDraft({...jeDraft20,date:"2027-02-01"},jeCtx20)
  .includes("future")
 &&validateJournalDraft({...jeDraft20,ref:"",lines:[
   {acc:"5060",debit:60000,credit:0},{acc:"1020",debit:0,credit:60000}]},
  jeCtx20).includes("ref"));
assert("phase20 approval threshold maker checker basis",
 approvalNeeded({lines:[{acc:"5060",debit:120000,credit:0},
  {acc:"1020",debit:0,credit:120000}]},jeCtx20.controls)
 &&!approvalNeeded(jeDraft20,jeCtx20.controls));
const jeOrig20={id:"JE-9",date:"2026-12-10",branch:"b1",memo:"Manual SAMPLE",
 source:"manual",status:"posted",lines:[
  {acc:"5060",debit:1000,credit:0,dims:{costCenter:"cc2"},description:"x"},
  {acc:"1010",debit:0,credit:1000,dims:{costCenter:"cc2"},description:"y"}]};
assert("phase20 reversal swaps every line keeps dims",
 canReverseJournal(jeOrig20).ok
 &&reversalLines(jeOrig20)[0].credit===1000
 &&reversalLines(jeOrig20)[1].debit===1000
 &&reversalLines(jeOrig20)[0].dims.costCenter==="cc2");
assert("phase20 system reversed and reversal entries blocked",
 canReverseJournal({...jeOrig20,source:"document"}).reason==="systemSource"
 &&canReverseJournal({...jeOrig20,status:"reversed"}).reason==="alreadyReversed"
 &&canReverseJournal({...jeOrig20,reversalOf:"JE-8"}).reason==="isReversal");
assert("phase20 correction plan needs reversal open date",
 correctionPlan(jeOrig20,{date:"2027-01-01"},[]).needsReversal
 &&correctionPlan(jeOrig20,{date:"2026-12-20"},
   [{month:"2026-12",active:true}]).errors.includes("locked"));
assert("phase20 duplicate signature finds same entry",
 findDuplicateJournal([jeOrig20],[],
  {date:jeOrig20.date,branch:"b1",memo:jeOrig20.memo,
   lines:jeOrig20.lines},"").id==="JE-9"
 &&!findDuplicateJournal([jeOrig20],[],
  {date:jeOrig20.date,branch:"b1",memo:jeOrig20.memo,
   lines:jeOrig20.lines,correctionOf:"JE-9"},""));
const jeChain20=stampJournalChain([
 {...jeOrig20,id:"JE-1"},{...jeOrig20,id:"JE-2",memo:"Second SAMPLE"}]);
assert("phase20 fingerprint chain verifies",
 verifyJournalChain(jeChain20).ok
 &&jeChain20[1].prevHash===jeChain20[0].hash);
const jeTamper20=JSON.parse(JSON.stringify(jeChain20));
jeTamper20[0].lines[0].debit=9999;
assert("phase20 fingerprint chain detects edit",
 !verifyJournalChain(jeTamper20).ok
 &&verifyJournalChain(jeTamper20).firstBroken==="JE-1");
const mig20=migratePhase20({accounts:jeAcc20,branches:jeBr20,seq:{je:5},
 journal:[{id:"JE-1",date:"2026-12-01",branch:"b1",
  memo:"فاتورة بيع INV-1",lines:[{acc:"1010",debit:100,credit:0},
   {acc:"5060",debit:0,credit:100}]},
  {id:"JE-2",date:"2026-12-02",branch:"b1",memo:"تسوية قديمة",
   lines:[{acc:"5060",debit:50,credit:0},
    {acc:"1010",debit:0,credit:50}]}],
 journalDrafts:[{id:"JD-7",date:"2026-12-03",branch:"b1",memo:"Draft",
  lines:[],status:"pending",createdBy:"Maker"},
  {id:"JD-7",date:"2026-12-03",branch:"b1",memo:"Duplicate",
   lines:[],status:"draft",createdBy:"Maker"}],
 postingControls:{approvalAbove:1000}});
assert("phase20 migration classifies preserves dedupes stamps",
 mig20.phase20&&mig20.journal.length===2
 &&mig20.journal[0].source==="document"
 &&mig20.journal[1].source==="legacy"
 &&mig20.journalDrafts.length===1&&mig20.seq.jdraft===8
 &&mig20.postingControls.approvalAbove===1000
 &&verifyJournalChain(mig20.journal).ok);
const jeRows20=journalControlSheetRows(mig20.journal,mig20.journalDrafts,
 mig20.postingControls,jeAcc20,jeBr20);
assert("phase20 control sheet rows shape and chain status",
 jeRows20.length===4
 &&jeRows20.every(r=>r.length===JOURNAL_CONTROL_EXPORT_HEAD.length)
 &&String(jeRows20[0][15]).includes("Chain ok"));
assert("phase20 month close counts journal drafts",
 monthCloseChecks({month:"2026-12",journal:[],invoices:[],bills:[],
  bankStatements:[],items:[],payments:[],periodLocks:[],
  agingResidualCustomer:0,agingResidualSupplier:0,
  journalDrafts:[{date:"2026-12-05",status:"pending",
   lines:[{acc:"5060",debit:10,credit:0},
    {acc:"1010",debit:0,credit:10}]}]})
  .some(c=>c.key==="journalDrafts"&&!c.ok&&c.count===1));
assert("phase20 source inference opening depreciation note",
 inferJournalSource("قيد افتتاحي")==="opening"
 &&inferJournalSource("إهلاك أصول شهر")==="depreciation"
 &&inferJournalSource("إشعار دائن CN-1")==="note");
assert("opening accounts BS only", openingAccounts([{code:"1010",type:"asset"},{code:"4010",type:"income"},{code:"3090",type:"equity"}]).length===1);
"""
    with tempfile.NamedTemporaryFile("w",suffix=".js",delete=False,encoding="utf-8") as f:
        f.write(js); path=f.name
    r=subprocess.run(["node",path],capture_output=True,text=True)
    print(r.stdout.strip()); print(r.stderr.strip())
    if r.returncode!=0: fails.append("node logic checks")
    os.unlink(path)
else:
    print("SKIP node logic checks (node unavailable)")

# --- wording pass: plain labels, no internal phase jargon visible ---
for phrase in ["أوامر بيع","إعادة الطلب","عملات أجنبية","إشعار دائن","أصول ثابتة","لوحة المتابعة",
               "نظام أصلي متكامل","original integrated system","Valid until","Quantity on hand",
               "Price tolerance","goods-received-not-invoiced","الانكشاف والحد لكل عميل",
               "دروس محاسبة بالعربي","Annual budget spread over months"]:
    check(f"wording: {phrase}", phrase in html)
for bad in ["أوأمر","المرحلة 19","Phase 19 —","قيمة قيمة الخردة","عأجل","GRIR"]:
    check(f"wording absent: {bad}", bad not in html)

print(f"\n{('ALL PASS' if not fails else str(len(fails))+' FAILURES')}")
sys.exit(1 if fails else 0)
