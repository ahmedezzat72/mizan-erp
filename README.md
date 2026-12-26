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
3. **Sales & Customers المبيعات والعملاء** — list + kanban, VAT/discount invoice posting, cash/bank collection, aging.
4. **Purchases & Suppliers المشتريات والموردون** — bills with VAT/discount, stock in, cash/bank payment, aging.
5. **Inventory المخزون** — items, values, low-stock alerts, count-variance posting.
6. **Treasury & Bank الخزينة والبنك** — balances from journal, quick receipt/payment/deposit, bank reconciliation.
7. **HR & Payroll الموارد البشرية والرواتب** — employees, cross-branch advances, deductions, net pay, payslip.
8. **Reports التقارير** — branch P&L, sales vs collections, expenses, formatted Excel/CSV export + print.
9. **Smart Import الاستيراد الذكي** — see above.
10. **Settings الإعدادات** — company, branches, currency, VAT, workspaces, backup/restore, cloud-coming-soon notice.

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
