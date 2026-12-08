import pandas as pd

df = pd.read_csv("clean_accounting_ap_transactions.csv", parse_dates=["invoice_date", "paid_date", "due_date"])



# Company overview
outstanding_ap = df[df["paid_date"].isna()]

total_approved_spending = df["approved_amount"].sum()
total_actual_spending = df["payment_amount"].sum()
ap_outstanding = outstanding_ap["approved_amount"].sum()
total_invoices = df["invoice_number"].nunique()
total_vendors = df["vendor"].nunique()
avg_invoice_amt = df["approved_amount"].mean()

# Spending analysis

top_5_vendors = df.groupby("vendor")["payment_amount"].sum().sort_values(ascending=False).head(5)
dept_spending = df.groupby("department")["payment_amount"].sum().sort_values(ascending=False)
account_spending = df.groupby("expense_account")["payment_amount"].sum().sort_values(ascending=False)

df["month_paid"] = df["paid_date"].dt.strftime("%Y-%m")
monthly_spending = df.groupby("month_paid")["payment_amount"].sum()


# Controls

missing_inv = df[df["invoice_number"].isna()]
# print(missing_inv[["transaction_id", "invoice_date", "vendor", "department", "payment_amount"]])

duplicated_inv = df[df["invoice_number"].duplicated()]
duplicated_inv = duplicated_inv.dropna(subset=["invoice_number"])
# print(duplicated_inv[["transaction_id", "invoice_number", "invoice_date", "vendor", "department", "payment_amount"]])

paid_inv = df.dropna(subset=["payment_amount"]).copy()
paid_inv["payment_difference"] = (
    paid_inv["payment_amount"] - paid_inv["approved_amount"]
)
payment_discrepancies = paid_inv[paid_inv["payment_difference"] != 0]
# print(payment_discrepancies[["transaction_id", "invoice_number", "invoice_date", "vendor",
                           #  "department", "approved_amount", "payment_amount", "payment_difference"]])

late_pmt = df.dropna(subset=["paid_date"]).copy()
late_pmt["days_late"] = (late_pmt["paid_date"] - late_pmt["due_date"]).dt.days
late_pmt = late_pmt[late_pmt["days_late"] > 0]
# print(late_pmt[["transaction_id", "invoice_number", "invoice_date", "vendor", "department", "payment_amount","days_late"]].sort_values(by="days_late", ascending=False))

large_transactions = df[df["approved_amount"] > 10000]
# print(large_transactions)

# AP status

as_of_date = pd.Timestamp("2026-08-31")

open_invoice = df[df["status"] == "Open"].copy()
#print(len(open_invoice))
#print(open_invoice["approved_amount"].sum())

open_invoice["days_overdue"] = (as_of_date - open_invoice["due_date"]).dt.days
overdue_ap = open_invoice[open_invoice["days_overdue"] > 0]
# print(overdue_ap)

open_invoice["aging_bucket"] = pd.cut(
    open_invoice["days_overdue"],
    bins=[float("-inf"), 0, 30, 60, 90, float("inf")],
    labels=["Not Due", "1-30 Days", "31-60 Days", "61-90 Days", "90+ Days"]
)
# print(
  #  open_invoice.groupby("aging_bucket")["invoice_number"].count()
# )

# Pivot Table
expense_pivot = df.pivot_table(index="department", columns="expense_account", values="approved_amount", aggfunc="sum")
pd.set_option('display.max_columns', None)
# print(df)

# Summary Report
top_expense_category = account_spending.index[0]
top_expense_amount = account_spending.iloc[0]

top_vendor = top_5_vendors.index[0]
top_vendor_amount = top_5_vendors.iloc[0]



print("ACCOUNTS PAYABLE REVIEW\n"
      "----------------------------------\n"
      f"Total Spending: ${total_actual_spending:,.2f} (actual) vs. ${total_approved_spending:,.2f} (approved)\n"
      f"Outstanding AP: ${ap_outstanding:,.2f}\n"
      f"Overdue AP: ${overdue_ap["approved_amount"].sum():,.2f}\n"
      "\n"
      f"Top Expense Category: {top_expense_category} (${top_expense_amount:,.2f})\n"
      f"Top Vendor: {top_vendor} (${top_vendor_amount:,.2f})\n"
      "\n"
      "Control Exceptions:  \n"
      f"Missing Invoice Numbers: {len(missing_inv)}\n"
      f"Duplicate Invoices: {len(duplicated_inv)}\n"
      f"Payment Discrepancies: {len(payment_discrepancies)}\n"
      f"Late Payments: {len(late_pmt)}\n"
      "\n"
)


