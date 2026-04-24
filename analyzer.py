import pandas as pd
from data_loader import load_and_clean

def analyze(df):
    print("==== BUSINESS ANALYSIS REPORT ====")

    #TOTAL REVENUE
    total_revenue=df["revenue"].sum()
    print(f"TOTAL REVENUE {total_revenue}")

    # REVENUE BY SALESPERSON
    print("\n--- Revenue by Salesperson ---")
    by_salesperson=df.groupby("salesperson")["revenue"].sum().sort_values(ascending=False)
    print(by_salesperson)

    # REVENUE BY PRODUCT
    print("\n--- Revenue by Product ---")
    by_prodcut=df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    print(by_prodcut)

    #REVENUE BY REGION
    by_region=df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    print(by_region)

    # DALIY REVENUE TREND
    print("\n--- Daily Revenue ---")
    daily = df.groupby("date")["revenue"].sum()
    print(daily)

    return by_salesperson,by_prodcut,by_region,daily
df = load_and_clean()
analyze(df)