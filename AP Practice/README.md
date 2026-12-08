# Accounts Payable Analytics

This Python and pandas project turns a practice accounts payable export into an invoice aging report and a spending and controls summary. It answers two questions an AP team would ask at month-end. How much is owed and past due? Which transactions warrant a closer look?

## What the scripts do

| File | Purpose |
| --- | --- |
| `Clean AP Export.py` | Standardizes department and vendor text, parses date columns, and writes the cleaned CSV. |
| `Report.py` | Compares approved and actual spending, summarizes outstanding and overdue AP, and flags missing or repeated invoice numbers, payment discrepancies, and late payments. |
| `Accounts Payable Aging Report.py` | Groups open invoices by days past due and summarizes outstanding balances by department and the vendor with the largest balance. |

## Run the analysis

Tested with Python 3.14.7 and pandas 3.0.5. Run these commands from the project directory with `accounting_ap_transactions.csv` in the same folder as the scripts. The first script generates `clean_accounting_ap_transactions.csv`, which the other two scripts read.

```sh
python -m pip install pandas==3.0.5
python "Clean AP Export.py"
python "Report.py"
python "Accounts Payable Aging Report.py"
```

## Sample results

The aging report uses August 31, 2026 as the reporting date for the practice dataset.

| Metric | Result |
| --- | ---: |
| Open invoices | 25 |
| Outstanding AP | $50,018.06 |
| Overdue invoices | 18 |
| Overdue AP | $23,387.98 |

The aging calculation uses invoice due dates. An open invoice due on the reporting date is classified as **Not Due**. The controls summary flags transactions for review. A flag alone does not establish a duplicate payment or a control failure.
