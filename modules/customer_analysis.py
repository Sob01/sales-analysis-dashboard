import pandas as pd

def get_top_customers(df: pd.DataFrame, top_n: int = 10) -> pd.DataFrame:
    agg_dict = {"Sales": "sum", "Order ID": "nunique", "Quantity": "sum"}
    if "Profit" in df.columns:
        agg_dict["Profit"] = "sum"

    cust = (
        df.groupby(["Customer ID", "Segment"], as_index=False)
        .agg(agg_dict)
        .rename(columns={"Order ID": "Frequency"})
        .sort_values("Sales", ascending=False)
        .head(top_n)
    )
    cust["Avg Order Value"] = (cust["Sales"] / cust["Frequency"]).round(2)
    return cust

def get_segment_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg_dict = {"Sales": "sum", "Customer ID": "nunique", "Order ID": "nunique"}
    if "Profit" in df.columns:
        agg_dict["Profit"] = "sum"

    return (
        df.groupby("Segment", as_index=False)
        .agg(agg_dict)
        .rename(columns={"Customer ID": "Customers", "Order ID": "Orders"})
        .sort_values("Sales", ascending=False)
    )