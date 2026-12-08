import pandas as pd

df = pd.read_csv("clean_accounting_ap_transactions.csv", parse_dates=["invoice_date", "paid_date", "due_date"])

as_of_date = pd.Timestamp("2026-08-31")

open_invoices = df[df["status"] == "Open"].copy()

open_invoices["days_past_due"] = (
    as_of_date - open_invoices["due_date"]
).dt.days

open_invoices["aging_bucket"] = pd.cut(
    open_invoices["days_past_due"],
    bins=[float("-inf"), 0, 30, 60, 90, float("inf")],
    labels=["Not Due", "1-30 Days", "31-60 Days", "61-90 Days", "90+ Days"]
)

invoice_count = open_invoices.groupby("aging_bucket")["days_past_due"].count()

total_overdue = open_invoices[open_invoices["aging_bucket"] != "Not Due"]

department_ap = open_invoices.groupby("department")["approved_amount"].sum()

vendor_max = open_invoices.groupby("vendor")["approved_amount"].sum()


print(f"Total Open Invoices: {len(open_invoices)}")
print(f"Total Amount Outstanding: ${open_invoices["approved_amount"].sum()}")
print(f"Total Overdue by Aging Bucket:  {total_overdue.groupby("aging_bucket")["approved_amount"].sum()}")
print(f"Total Overdue Invoices: {len(total_overdue)} (${total_overdue["approved_amount"].sum():,.2f})")
print(f"Outstanding AP by Department:  {department_ap}")
print(f"Most owed vendor:  {vendor_max.idxmax()} (${vendor_max.max()})")