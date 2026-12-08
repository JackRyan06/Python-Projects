import pandas as pd

df = pd.read_csv("clean_accounting_ap_transactions.csv", parse_dates=["invoice_date", "paid_date", "due_date"])

pd.set_option('display.max_columns', None)
# useful columns: ["transaction_id", "invoice_number", "vendor", "approved_amount", "payment_amount", "invoice_date"]

# Find duplicated invoice numbers
    # exceptions = df[df["invoice_number"].duplicated().notna()]

    # print(exceptions[["transaction_id", "invoice_number", "vendor", "approved_amount", "payment_amount", "invoice_date"]])

# Find payment discrepancies
    # df["payment_difference"] = df["payment_amount"] - df["approved_amount"]

    # payment_difference = df[df["payment_difference"] != 0]
    # payment_difference = payment_difference.dropna(subset=["payment_amount"])
    # print(payment_difference[["transaction_id", "invoice_number", "vendor", "approved_amount", "payment_amount", "invoice_date","payment_difference"]])

# Find late payments
"""
df["days_late"] = (df["paid_date"] - df["due_date"]).dt.days

days_late = df[df["days_late"] > 0]
print(f"Num of Late Payments: {len(days_late)}")
print(f"Latest Payment:  {days_late["days_late"].max()}")

frequently_late = (df.groupby("vendor")["days_late"]
    .count()
    .reset_index()
                   )

print("Most Frequently Late:  \n"
      f"{frequently_late.sort_values(by=["days_late"], ascending=False)}")
"""

# Large Transactions
"""
Create a filter for transactions with:
approved_amount > 10000
There should be 3.
Now make it more interesting:
Instead of only using $10,000, calculate the average invoice amount and determine which transactions are substantially above average.
You can decide what "substantially" means.
"""
"""
large_transactions = df[df["approved_amount"] > 10000]

df["avg_invoice"] = df["approved_amount"].mean()
above_avg_transactions = df[(df["approved_amount"] - df["avg_invoice"]) > 2000]
print(f"Transactions over $10,000:  {len(large_transactions)}")
print(f"Average Invoice Amount:  {df["avg_invoice"].min()}")
print(above_avg_transactions[["transaction_id", "vendor", "approved_amount"]])
"""