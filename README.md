# Mizan ERP | ميزان

**نظام إدارة موارد مؤسسات (ERP) ويب أصلي ومتكامل، يعمل محليًا أولًا (local-first) وقابل للاستخدام الفعلي** — محاسبة، مبيعات، مشتريات، مخزون، خزينة وبنك، موارد بشرية ورواتب، وتقارير، مع مساحات عمل منفصلة لكل شركة/مستخدم على نفس الجهاز، واستيراد ذكي من Excel/CSV، وتصدير Excel منسّق، ونسخ احتياطي واستعادة. كل عملية ترحّل قيودها المحاسبية فورًا، فتتحرك لوحة القيادة وميزان المراجعة وقائمة الدخل والميزانية العمومية لحظيًا مع فحص فرق صفر.

An original, integrated, **local-first ERP web application usable for real work**: accounting, sales, purchases, inventory, treasury & bank, HR & payroll, and reports, with separate workspaces per company/user on the same device, smart Excel/CSV import, formatted Excel export, and backup/restore. Every action posts its journal entry instantly, so the dashboard, trial balance, P&L and balance sheet update live with zero-difference checks.

> ⚠️ **تنبيه: البيانات غير مضمونة بالكامل وقد تتعطل الخدمة أو تُفقد البيانات في أي وقت — نزّل نسخة احتياطية بانتظام ولا تعتمد على البرنامج كمصدر وحيد.**
> **Warning: data is not fully guaranteed and the service may stop or data may be lost at any time — download backups regularly and do not rely on this app as your only source.**
>
> حاليًا البيانات محفوظة في متصفحك فقط على هذا الجهاز (localStorage)؛ فرمتة الجهاز أو مسح بيانات المتصفح يفقدها ما لم تنزّل نسخة احتياطية JSON من الإعدادات. الحسابات السحابية (Supabase مجانًا) مرحلة ثانية مخططة وليست مفعّلة الآن، وحتى بعدها الخطة المجانية قد تتوقف مؤقتًا والبيانات غير مضمونة بالكامل.
>
> Currently data is saved in your browser only on this device (localStorage); formatting the device or clearing browser data loses it unless you download a JSON backup from Settings. Cloud accounts (free Supabase) are a planned phase 2 and are not active yet, and even then the free tier may pause and data is not fully guaranteed.

> Designed by **Ahmed Ezzat Ahmed** (accountant — financial reporting, restaurant P&L, revenue reconciliation & Excel systems, Cairo & Remote). This is an original system: it is **not Odoo**, uses no Odoo code/branding/design, and makes **no claim of Odoo experience**. Built with AI assistance. The **Demo | تجريبي** workspace uses fully fictional SAMPLE data; create your own workspace for real data.

## Phase 11 expansion (2026-12-27) | توسعة المرحلة الحادية عشرة

- **Returns / RMA مرتجعات** — a return request is created from a posted invoice for one item line with quantity, reason (damaged, wrong item, defective, expiry, customer request), action (refund, replace, repair), stock disposition (restock sellable, quarantine not sellable, scrap), restocking fee percent and a responsible person. Returnable quantity is invoiced minus already-noted minus quantities reserved by open return requests, so the same goods cannot be returned twice. Outside the item return window is an explicit warning needing approval, not a silent pass.
- **Lifecycle دورة المرتجع** — requested to approved (approver must differ from the responsible person) or rejected with reason, then received, inspected (disposition can change at inspection), settled and closed. Nothing posts and no stock moves before settlement.
- **Settlement تسوية** — refund and replace settle through a credit note linked to the invoice and the return request, targeted at the returned item only; the restocking fee stays owed by the customer instead of being credited. Restock returns sellable stock, quarantine moves value to **1046 مخزون مرتجعات تحت الفحص** without making it sellable, scrap returns no stock. Replace also creates a draft sales order for the replacement. Repair creates no credit note; its paid repair cost posts to **5090** from the selected cash/bank account.
- **Credit limits حدود ائتمان** — the applicable limit comes from the customer, then the customer group, then the company fallback; zero inherits the next level. Exposure is open posted invoices plus confirmed unbilled sales orders (optional in policy), with overdue shown separately against an optional overdue tolerance. Policy is warn with a documented override reason, or hard block. A customer credit hold always blocks confirming/posting new sales while drafts remain allowed. Bypassing the check at sales-order stage moves the check to the invoice, it never removes it.
- **Where checked** — confirming a sales order, confirming or posting a sales invoice, and posting a draft invoice (an invoice created from an order does not double-count that order). The credit checker explains limit source, open, unbilled orders, overdue, available, projected and the decision before any transaction.
- **Migration and export** — Phase 1-10 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 11. Excel export gained Returns and Credit Limits sheets. Inside-inspected free sources logged in `research-mizan-phase11-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 10 expansion (2026-12-27) | توسعة المرحلة العاشرة

- **Price lists قوائم اسعار** — selling/buying/both lists, enabled or disabled without deletion, one default per type, validity, branch and channel scope. Item prices live inside the list with quantity tiers and their own validity. A customer or supplier can carry a group and a default list that is auto-chosen, with explicit list selection on the document overriding it; an expired or disabled party list falls back to the default list instead of pricing at a stale rate.
- **Discount rules قواعد خصم** — repeatable rules by item, category, all items or whole transaction; party or party group, specific price list, branch, channel and coupon; quantity and amount ranges and validity. Results are fixed rate, discount percent, discount amount per unit, margin on cost, or a free item per buy quantity. Higher priority wins, then specificity (item over category over all, party over group); stackable rules compound in order, a non-stackable rule stands alone. Rounding to a multiple applies before an extra fee. A margin floor warns, or optionally clamps the price up to the floor. Disabling a rule keeps its configuration and history; same-priority overlapping rules are flagged for review.
- **Price checker فاحص سعر** — explains base price, chosen list and why, each applied rule in order, final unit price, total discount, net ex-tax, free quantity, margin on cost, below-cost and margin-floor warnings, and how many more units reach the next tier.
- **Document integration** — quotations, sales orders and sales invoices can apply pricing to item lines at creation (explicit checkbox, list and coupon fields); the line keeps its pricing trace, applied rule ids and free quantity. Service lines are untouched and old documents are never silently repriced. Manual price remains the base when no list or rule applies.
- **Migration and export** — Phase 1-9 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 10. Excel export gained Price Lists, Item Prices and Pricing Rules sheets. Inside-inspected free sources logged in `research-mizan-phase10-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 9 expansion (2026-12-27) | توسعة المرحلة التاسعة

- **Reorder planning تخطيط اعادة الطلب** — per-item minimum/maximum, safety stock, lead days, average daily use, pack multiple and preferred supplier. Projected stock is on hand plus incoming purchase orders minus remaining confirmed sales-order demand; threshold is the greater of minimum and safety plus daily use times lead days. Suggestions fill to maximum rounded to the pack multiple, with days of cover, estimated stockout date and priority. This is a manual review list, never an auto-order: generating suggestions creates draft purchase orders only, with no journal or stock movement.
- **Sales quotations عروض اسعار بيع** — customer or lead, valid-till date, payment/delivery terms and multi-line items/services. Alternative lines are excluded from totals. Draft to open freezes the version; revision creates a new version and keeps the old as superseded evidence; lost requires a reason; expired quotes cannot convert. Acceptance converts once to a draft sales order for review and reservation. A quotation reserves no stock and posts no journal.
- **Supplier quotations عروض موردين** — supplier reference, validity, expected delivery, payment days, freight and terms. Comparison by item uses landed ex-tax cost per stock unit including freight share, with a transparent score (price 60, lead 25, payment 15); cheapest is flagged but never auto-selected. Selection requires a reason and converts once to draft purchase orders. Supplier quotes move no stock and post no journal.
- **Migration and export** — Phase 1-8 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 9. Excel export gained Reorder Plan, Sales Quotes, Supplier Quotes and Quote Compare sheets. Inside-inspected free sources logged in `research-mizan-phase9-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 8 expansion (2026-12-27) | توسعة المرحلة الثامنة

- **Sales orders اوامر بيع** — multi-line customer orders with promised date, customer reference and invoicing policy. Draft orders do nothing; confirming an order reserves available stock oldest-order-first, partially when stock is short, with shortage shown. Reservation creates no journal and does not reduce on-hand stock; available-to-promise is on hand minus reserved, and direct invoices cannot take reserved stock.
- **Delivery notes اذون تسليم** — partial delivery per line with receiver and vehicle/shipment reference; the remainder stays open as a backorder. Posted delivery reduces stock and debits **1045 بضاعة مسلمة غير مفوترة** / credits inventory at FIFO or moving-average cost. Service lines deliver with no stock movement.
- **Invoicing policy سياسة فوترة** — bill on delivered quantities (default for goods) creates a draft invoice only for delivered-not-invoiced qty; bill on ordered quantities can invoice before delivery for services or advances. Posting an invoice for already-delivered qty clears 1045 to COGS and never reduces stock twice; qty invoiced before delivery is not stock-reduced again when it later ships. Delivered % and billed % are tracked per order.
- **Close balance قفل الرصيد** — closing the undelivered/unbilled remainder with a reason releases reservation without cancelling deliveries or invoices; cancelling is only allowed before any delivery or invoicing. Overdue promised orders are flagged.
- **Migration and export** — Phase 1-7 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 8. Excel export gained Sales Orders, Deliveries and Reservations sheets. Inside-inspected free sources logged in `research-mizan-phase8-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 7 expansion (2026-12-27) | توسعة المرحلة السابعة

- **Multi-line documents مستندات متعددة الاسطر** — sales invoices and supplier bills now carry document lines: item or service, description, quantity, unit, price, line discount, line tax rate and account. Add, duplicate or remove lines with a live net/discount/tax/total preview; header totals are the exact piastre sum of lines, and the Lines button opens every line with a header-difference check for print/review.
- **Posting by line ترحيل بالسطر** — drafts still create no journal or stock movement. Posting splits revenue by line income account, consumes stock and COGS per item by FIFO/moving average, adds purchase stock per line after purchase-unit conversion, and posts non-stock purchase lines to their expense account. Service lines never move stock. Credit/debit notes reverse proportionally and distribute returned quantity across item lines.
- **Legacy migration ترحيل القديم** — Phase 1-6 documents without lines migrate to one legacy line preserving net, discount, tax and total exactly; header item/qty fields remain for compatibility. Older backups restore and migrate; backup format was version 7.
- **Import and export** — import rows with the same reference, party, date and branch group into one multi-line document (collected/paid is taken as the group maximum so a repeated header amount is not doubled). Excel export gained Sales Lines and Purchase Lines sheets. PO-linked bills must contain only the PO item, and three-way match counts only PO-item lines. Inside-inspected free sources logged in `research-mizan-phase7-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 6 expansion (2026-12-27) | توسعة المرحلة السادسة

- **Three-way match مطابقة ثلاثية** — purchase order, goods receipt (accepted/rejected with condition note) and linked supplier bill are compared after unit conversion. Billed quantity cannot exceed accepted-not-yet-billed without an over-billed hold; price tolerance is the smaller of percent and cash cap; exceptions are held from suggested payment until released with a name and reason. Posted receipts debit Inventory / credit **2060 GRIR**; linked bills clear GRIR and put price difference on **5080**, without adding stock twice. Legacy bills without a PO keep the previous direct inventory posting.
- **Unit conversion تحويل وحدات** — each item has stock unit, purchase unit and factor (stock units per purchase unit). Purchase documents keep their own unit/factor snapshot; stock moves in stock unit only, and implied stock price is purchase price divided by factor.
- **FIFO and moving average** — valuation method per item, cost layers with date/reference, sales COGS and supplier returns/count shortages consume by method, moving average recalculates on receipt only, method locks after stock movement, layer quantity/value checks are visible. Backdated entries do not auto-repost old journals; correct by note or adjustment.
- **Migration and export** — Phase 1-5 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 6. Excel export gained Purchase Orders, Goods Receipts, Three-Way and Stock Layers sheets. Inside-inspected free sources logged in `research-mizan-phase6-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 5 expansion (2026-12-27) | توسعة المرحلة الخامسة

- **Guided setup اعداد موجه** — 12 steps computed from real data (company/branches, chart review confirm, customers, suppliers, items, employees, opening posted, clearing zero, first document, bank statement, backup) with progress bar. Business type (general/trading/restaurant/services/clinic/construction) suggests extra accounts added only if missing; go-live date sets the opening date to the day before.
- **Opening balances sheet شيت ارصدة افتتاحية** — Excel-like grid (A/B/C columns, row numbers, sticky header, Enter/arrow-down navigation, paste from Excel as code/debit/credit with numbered row errors, CSV import/export). Balance-sheet accounts only, debit or credit per account, live totals and difference, journal preview before posting, difference on 3090 opening clearing then a close-to-capital action, correction by reversal journal never silent deletion, period lock respected. Pre-post checks compare open customer/supplier documents and stock value against the sheet and warn against entering the same balance in two places.
- **Arabic learning layer طبقة تعليم عربية** — 7 short original lessons (debit/credit, opening journal, trial balance, P&L vs balance sheet, prepaid/accrual/depreciation, bank matching by exception, month close) each with a numeric example and an interactive exercise with instant explanation; progress saved per workspace. Basics only, not tax advice.
- **Migration and export** — Phase 1-4 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 5. Excel export gained Opening and Setup sheets. Inside-inspected free sources logged in `research-mizan-phase5-inside-2026-12-27.md` (ideas only, original implementation).

## Phase 4 expansion (2026-12-27) | توسعة المرحلة الرابعة

- **Schedules with preview and approval جداول بمعاينة واعتماد** — recurring journals, prepaid expenses, deferred revenue, accruals and straight-line depreciation (cost, salvage, installments, every 1/3/6/12 months). Basis is equal months or actual days; the last installment absorbs rounding so installments sum exactly to the allocable total. Nothing posts silently: each installment is previewed and approved by a name different from the creator, period lock blocks posting, stop/resume is supported, and schedules with posted installments cannot be deleted.
- **Suggested accounts حسابات مقترحة** — prepaid Dr expense Cr 1060, deferred Dr 2040 Cr income, depreciation Dr 5070 Cr accumulated depreciation 1070, accrual Dr expense Cr 2050; accounts are selectable and migration adds them if missing.
- **Analytical dimensions ابعاد تحليلية** — branch, channel, project and cost center tags on manual-journal and schedule lines without bloating the chart of accounts. Monthly P&L by each dimension shows untagged explicitly and reconciles to the month net with a zero check. Optional cost-center percentage split (for example Ops:60, Admin:40) must total 100 and splits exactly to the piastre.
- **Migration and export** — Phase 1/2/3 workspaces and older backups migrate automatically, existing data preserved. Backup format is now version 4. Excel export gained Schedules, Installments and Dimensions sheets. SAMPLE schedules are preview-only and do not change SAMPLE totals until approved.

## Phase 3 expansion (2026-12-27) | توسعة المرحلة الثالثة

- **Bank matching by exception مطابقة البنك بالاستثناء** — import a bank statement (`.xlsx`/`.xls`/`.csv`, Arabic/English headers), review column mapping (saved by header name for next time), preview valid lines and numbered row errors (invalid date, zero amount, duplicates skipped), then apply. Match proposals are ranked exact reference+amount, then amount within a 7-day window, then amount-only flagged for careful review; nothing matches until you approve each proposal. Manual matching only accepts the same amount.
- **Exceptions الاستثناءات** — unmatched statement lines are classified (bank charges, interest, direct debit, bounced cheque, bank error, unclassified), can create the missing balanced journal in one click (bank vs chosen account), or move to trash. **Rules القواعد** (direction, description/reference contains/starts/is, optional amount limit, proposed account) only *propose* a category for review — they never post silently.
- **Adjusted balances ارصدة معدلة** — enter the statement ending balance; adjusted book (book + unmatched statement lines) vs adjusted statement (statement + unmatched book lines) with an explicit zero-difference check. The SAMPLE demo statement mirrors the seed bank journals plus SAMPLE charges/interest exceptions, so the adjusted difference is zero once those two exceptions are journalled.
- **Month-close checks and period lock فحوصات اقفال وقفل فترة** — automated checks for the selected month: unbalanced journals, draft/confirmed documents, unresolved bank exceptions, negative stock, unallocated payments, AR/AP aging residual vs ledger, and lock status. Locking warns about open checks and needs a reason; a locked month blocks new postings into it, and unlocking needs a documented reason.
- **Audit log سجل تدقيق** — Phase 3 actions (statement import, matches, classification, exception journals, rules, lock/unlock, trash/restore/purge, document posting) record who (workspace), when, record, before/after and reason. Local-first honesty: this is a device-local log, not a tamper-proof cloud audit trail.
- **Trash with explained blockers سلة بعوائق مفهومة** — only drafts and unmatched statement lines enter trash and can be restored (blocked with a reason if the date sits in a locked period or the id already exists); posted documents are never deleted — the alternative is a credit/debit note, and linked notes/payments or a locked period are named as blockers.
- **Migration** — Phase 1/2 workspaces and older backups migrate automatically (new bank/rules/locks/audit/trash collections start empty, existing data preserved). Backup format is now version 3. Excel export gained Bank Statement, Bank Rules, Audit Log, Period Locks and Trash sheets.

## Phase 2 expansion (2026-12-27) | توسعة المرحلة 2 الثانية

- **Document lifecycle دورة المستند** — sales invoices and supplier bills move **draft → confirmed → posted → partially/fully paid → returned**. Drafts/confirmed documents create **no journal and no stock movement**; posting creates the journal(s), moves stock, and links them to the document. A posted document is **never silently deleted** (only drafts can be deleted); corrections/returns happen through a **credit note (sales) / debit note (purchases)** with amount, returned quantity to stock, and reason, reversing revenue/inventory and VAT proportionally.
- **«شوف القيد» View journal** — every invoice/bill (and statement movement) opens its linked journal entries with accounts, debit/credit and totals; drafts explain that no journal exists until posting.
- **Collection/payment allocation تخصيص التحصيل والسداد** — enter party + amount + date + cash/bank; allocation defaults to **oldest due first**, each document amount is manually editable before confirming, validation blocks over-allocation, and any excess stays as a visible **unallocated (advance/on-account) payment**.
- **Professional party statement كشف حساب طرف** — customer/supplier statement with opening balance, dated movements with references (invoices, allocated/unallocated payments, credit/debit notes), running balance, closing balance, open/overdue/paid summary, period filter and print.
- **AR/AP aging tied to the ledger أعمار مربوطة بالأستاذ** — aging buckets by due date as of today plus a reconciliation card: open documents vs AR/AP control account, less unallocated payments and excess returns, with an explicit **zero-check**; any residual is labelled as manual/legacy entries not linked to a document (the SAMPLE demo's aggregate seed journals show such a residual honestly).
- **Migration** — Phase 1 workspaces migrate automatically: existing documents become posted with journal links inferred from memos and legacy allocation records for amounts already paid; no data is discarded. Backup format is now version 2 (older backups still restore and migrate).
- Excel export gained document state/open columns plus **Payments & allocations**, **Return notes**, and **Aging reconciliation** sheets.

## Real-use features | الاستخدام الفعلي

- **Workspaces مساحات العمل** — multiple isolated companies/users on one device (separate localStorage namespace each), create empty (real data) or SAMPLE, switch, rename, delete (with confirm), optional local PIN (device lock only, not cloud security). Existing demo data migrates to the Demo workspace without loss.
- **Smart import الاستيراد الذكي** — upload `.xlsx` / `.xls` / `.csv` (SheetJS via CDN; CSV works offline with a built-in parser). Types: sales invoices, purchase bills, journal entries, items, customers, suppliers, employees. Columns auto-mapped by Arabic/English synonyms (التاريخ، الصنف، المورد، العميل، الكمية، السعر، المبلغ، الضريبة، الخصم، التحصيل، الفرع، الحساب، مدين، دائن، البيان…) even when unordered; you can remap each column, preview rows, validate (ok/skipped with reasons), then import posts through the accounting logic (sales → AR/revenue/VAT/discount/collection; purchases → inventory/AP/VAT/discount/payment; journal groups must balance). Downloadable CSV template per type. Arabic-Indic digits (٠١٢٣) and thousand separators accepted.
- **Formatted Excel export تصدير Excel منسّق** — full workbook (Summary, P&L, Trial Balance, Journal, Sales, Purchases, Inventory, Customer Aging, Supplier Aging, Payroll) as styled tables: title rows, teal headers, banded rows, borders, number formats, totals, RTL sheets, frozen panes, filters, print setup (ExcelJS via CDN; SpreadsheetML `.xls` fallback offline). Single P&L export too. File name includes workspace + date.
- **Backup/restore النسخ الاحتياطي** — one-click JSON backup download (also from the warning banner), restore with overwrite confirm, 7-day backup reminder.
- **VAT split** on invoices/bills using the settings rate, discounts, and collections/payments choose cash or bank.
- **Cloud accounts (coming soon) الحسابات السحابية قريبًا** — placeholder only, no fake login; free-tier pause/loss risk explained in Settings.

## Modules | الوحدات

1. **Dashboard لوحة القيادة** — KPIs, SVG charts, branch + month filters.
2. **Accounting المحاسبة** — chart of accounts, balanced journal entries, ledger, trial balance, P&L, balance sheet, live from the journal.
3. **Sales & Customers المبيعات والعملاء** — list + kanban by lifecycle state, draft/confirm/post, view journal, allocation oldest-first, credit notes, party statement, aging reconciled to AR control.
4. **Purchases & Suppliers المشتريات والموردون** — bills with VAT/discount, draft/confirm/post, view journal, payment allocation, debit notes, supplier statement, aging reconciled to AP control.
5. **Inventory المخزون** — items, values, low-stock alerts, count-variance posting.
6. **Treasury & Bank الخزينة والبنك** — balances from journal, quick receipt/payment/deposit, bank statement import with saved mapping, match proposals by exception, proposal-only rules, adjusted-balance zero check, month-close checks, period lock, audit log and trash.
7. **HR & Payroll الموارد البشرية والرواتب** — employees, cross-branch advances, deductions, net pay, payslip.
8. **Reports التقارير** — branch P&L, sales vs collections, expenses, formatted Excel/CSV export + print.
9. **Smart Import الاستيراد الذكي** — see above.
10. **Setup & Learn الاعداد والتعليم** — guided setup, opening balances sheet, Arabic lessons.
11. **Settings الإعدادات** — company, branches, currency, VAT, workspaces, backup/restore, cloud-coming-soon notice.

## Features

- Arabic RTL first with English toggle.
- App-launcher home, top bar (workspace/company/branch/month switchers, import/export, search, notifications), sidebar navigation.
- Fully responsive: phone, tablet/iPad, laptop, desktop — no horizontal overflow, internal table scroll, 44px targets, 16px inputs, safe-area.
- Single `index.html`; SheetJS + ExcelJS load from CDN for xlsx import/export styling, with offline CSV import and `.xls` export fallbacks.

## Files

- `index.html` — the whole application.
- `sample-data.csv` — sample chart of accounts / opening balances extract.
- `preview.svg` — illustrated preview (not a screenshot).
- `tests/run_tests.py` — verification: structure, workspaces/import/export/backup features, import-mapping/Arabic-digit/journal-grouping logic via Node, responsive breakpoints, honest warnings.

## Author

Ahmed Ezzat Ahmed — Accountant | Financial reporting, restaurant P&L, revenue reconciliation & Excel systems. Cairo & Remote.
Portfolio: https://ahmedezzat72.github.io/ · GitHub: https://github.com/ahmedezzat72

> Visual polish 2026-12-27: larger small text (brand/KPI notes/tags), tabular numbers, KPI overflow wrap, visible keyboard focus, 44px touch targets, reduced-motion support.
