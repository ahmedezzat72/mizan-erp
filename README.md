# Mizan ERP | ميزان

**نظام إدارة موارد مؤسسات (ERP) ويب أصلي ومتكامل** — محاسبة، مبيعات، مشتريات، مخزون، خزينة وبنك، موارد بشرية ورواتب، وتقارير. كل عملية ترحّل قيودها المحاسبية فورًا، فتتحرك لوحة القيادة وميزان المراجعة وقائمة الدخل والميزانية العمومية لحظيًا مع فحص فرق صفر.

An original, integrated ERP web application: accounting, sales, purchases, inventory, treasury & bank, HR & payroll, and reports. Every action posts its journal entry instantly, so the dashboard, trial balance, P&L and balance sheet update live with zero-difference checks.

> **SAMPLE portfolio project** with fully fictional data, designed by **Ahmed Ezzat Ahmed** (accountant — financial reporting, restaurant P&L, revenue reconciliation & Excel systems, Cairo & Remote). This is an original system: it is **not Odoo**, uses no Odoo code/branding/design, and makes **no claim of Odoo experience**. Built with AI assistance. Data is stored only in your browser (localStorage).

## Modules | الوحدات

1. **Dashboard لوحة القيادة** — KPIs (sales, collections, expenses, net profit, cash/bank, receivables/payables, stock value), SVG charts, branch + month filters.
2. **Accounting المحاسبة** — chart of accounts, manual journal entries (blocked unless balanced), general ledger per account, trial balance, P&L, balance sheet — all computed live from the journal.
3. **Sales & Customers المبيعات والعملاء** — list + kanban invoices, new invoice posts AR/Sales and COGS/Inventory and moves stock, one-click collection posts Bank/AR, customer aging.
4. **Purchases & Suppliers المشتريات والموردون** — supplier bills post Inventory/AP and add stock, one-click payment, supplier aging.
5. **Inventory المخزون** — items, quantities/values, low-stock alerts, physical-count variance adjustment posting to COGS/Inventory or Inventory/Other income.
6. **Treasury & Bank الخزينة والبنك** — cash/bank balances from journal, quick receipt/payment/deposit, bank-reconciliation checklist with live difference.
7. **HR & Payroll الموارد البشرية والرواتب** — employees, cross-branch advances, deductions, net-pay calculation, printable payslip.
8. **Reports التقارير** — P&L by branch, sales vs collections reconciliation with difference, expenses by category, CSV export + print.
9. **Settings الإعدادات** — company name, branches, currency (EGP), VAT rate, reset sample data.

## Features

- Arabic RTL first with English toggle.
- App-launcher home with module tiles, top bar (company/branch/month switchers, search, notifications), sidebar navigation.
- Fully responsive: phone, tablet/iPad (portrait + landscape), laptop, desktop — no horizontal overflow, tables scroll internally, 44px touch targets, 16px inputs, safe-area insets.
- Single `index.html`, **no external dependencies or CDN** — open it directly in any browser.
- localStorage persistence with one-click reset to sample data.

## Files

- `index.html` — the whole application.
- `sample-data.csv` — sample chart of accounts / opening balances extract.
- `preview.svg` — illustrated preview (not a screenshot).
- `tests/run_tests.py` — static verification: key functions/ids, balanced sample journal logic, no external URLs except portfolio/GitHub, responsive breakpoints.

## Author

Ahmed Ezzat Ahmed — Accountant | Financial reporting, restaurant P&L, revenue reconciliation & Excel systems. Cairo & Remote.
Portfolio: https://ahmedezzat72.github.io/ · GitHub: https://github.com/ahmedezzat72
