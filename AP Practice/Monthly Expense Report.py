from heapq import nlargest
from operator import concat
from os import killpg

import pandas as pd

df = pd.read_csv(
    "clean_accounting_ap_transactions.csv",
    parse_dates=["invoice_date", "paid_date", "due_date"]
)

"""
department_spending = (
    df.groupby("department")["approved_amount"]
    .sum()
    .reset_index()
)

print(department_spending)
"""
"""
expenses_spending = (
    df.groupby("expense_account")["approved_amount"]
    .sum()
    .reset_index()
)

largest_expense_account = expenses_spending.loc[
    expenses_spending["approved_amount"].idxmax()]


smallest_expense_account = expenses_spending.loc[
    expenses_spending["approved_amount"].idxmin()]

percent_expense_account = (
    largest_expense_account["approved_amount"]
    / df["approved_amount"].sum()
)
print("Account Spending:  ")
print("\tLargest:", largest_expense_account["expense_account"])
print("\t\tAmount:", largest_expense_account["approved_amount"])

print("\tSmallest:", smallest_expense_account["expense_account"])
print("\t\tAmount:", smallest_expense_account["approved_amount"])

print(f"\tLargest proportion: {percent_expense_account:.2%}")
"""

"""
df["invoice_month"] = df["invoice_date"].dt.strftime("%Y-%m")

monthly_spending = (
    df.groupby("invoice_month")["approved_amount"]
    .sum()
    .reset_index()
)

print(monthly_spending)
"""
vendor_analysis = input("Choose from the options below:  \n"
    "\t1. Total Spending by Vendor\n"
    "\t2. Top 5 Vendors\n"
    "\t3. Average Spending by Vendor\n"
    "\t4. Total Transactions by Vendor\n"
    "\t5. Exit\n"
).strip().lower()

if vendor_analysis in ["1", "spending by vendor", "total spending by vendor"]:
    spending_by_vendor = (
        df.groupby("vendor")["approved_amount"]
        .sum()
        .reset_index()
    )

    print(spending_by_vendor)
elif vendor_analysis in ["2", "top 5 vendors"]:
    spending_by_vendor = (
        df.groupby("vendor")["approved_amount"]
        .sum()
        .reset_index()
    )

    top_5_vendors = (
        spending_by_vendor
        .sort_values("approved_amount", ascending=False)
        .head(5)
    )

    print(top_5_vendors)
elif vendor_analysis in ["3", "average spending by vendor"]:
    average_by_vendor = (
        df.groupby("vendor")["approved_amount"]
        .mean()
        .reset_index()
    )
    print(average_by_vendor)
elif vendor_analysis in ["4", "total transactions by vendor"]:
    total_transactions_by_vendor = (
        df.groupby("vendor")["approved_amount"]
        .count()
        .reset_index()
    )
    print(total_transactions_by_vendor)
elif vendor_analysis in ["5", "exit"]:
    StopIteration

