import pandas as pd

def load_and_clean():
    df=pd.read_csv("data/sales_data.csv")

    print("=== RAW DATA INFO ===")
    print(f"TOTAL rows {df.shape[0]}")
    print(f"TOTAL column {df.shape[1]}")
    print("\nMissing values in each column:")
    print(df.isnull().sum())

    df=df.dropna(subset=["quantity","unit_price"])
    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(int)
    print(f"\n ROW AFTER CLEANING {df.shape[0]}")
    df["revenue"]=df["quantity"]* df["unit_price"]
    print("\nfirst 5 rows with revenue column:")
    print(df.head())


    return df
load_and_clean()