import pandas as pd

df = pd.read_csv("accounting_ap_transactions.csv")

clean_df = df.copy()

#Find missing invoices
    # missing_invoice = df.loc[df["invoice_number"].isna()]

    # print(missing_invoice[
        # ["transaction_id", "invoice_date", "invoice_number", "vendor", "payment_amount", "status"]
          # ])

# Cleans Department Titles, but inefficient
    # df.loc[df["department"] == "finance", "department"] = "Finance"
    # df.loc[df["department"] == "SALES", "department"] = "Sales"

    # Better way:
clean_df["department"] = clean_df["department"].str.title()
    # print(df["department"].unique()) ---> no more unique values now

# Fix White Space and Capitalization Errors
clean_df["vendor"] = clean_df["vendor"].str.strip()
clean_df.loc[clean_df["vendor"] == "amazon business", "vendor"] = "Amazon Business"

    # print(df["vendor"].unique())

# Convert invoice_date, paid_date, due_date Into Actual Dates
    # WRONG - converts all 3 columns into one date string
        # dates = str(df[["invoice_date", "paid_date", "due_date"]])
        # pd.to_datetime(dates, errors="coerce")

        # print(dates)
    #Correct:
clean_df["invoice_date"] = pd.to_datetime(clean_df["invoice_date"], errors="coerce")
clean_df["paid_date"] = pd.to_datetime(clean_df["paid_date"], errors="coerce")
clean_df["due_date"] = pd.to_datetime(clean_df["due_date"], errors="coerce")

# Find Duplicate Invoice Numbers
    # duplicated_invoice = df.loc[
        # df.duplicated(["invoice_number"], keep=False)
        # & df["invoice_number"].notna()
    # ]
    # print(duplicated_invoice)

print(clean_df)
clean_df.to_csv("clean_accounting_ap_transactions.csv", index=False)

