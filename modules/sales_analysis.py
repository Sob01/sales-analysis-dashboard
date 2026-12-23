import pandas as pd

def get_monthly_trends(df: pd.DataFrame) -> pd.DataFrame:
    agg_dict = {"Sales": "sum", "Order ID": "nunique", "Quantity": "sum"}
    if "Profit" in df.columns:
        agg_dict["Profit"] = "sum"

    trend = (
        df.groupby("Month", as_index=False)
        .agg(agg_dict)
        .rename(columns={"Order ID": "Orders"})
        .sort_values("Month")
    )
    return trend

def get_yearly_comparison(df: pd.DataFrame) -> pd.DataFrame:
    yoy = (
        df.groupby(["Year", "Month_Num", "Month_Name"], as_index=False)["Sales"]
        .sum()
        .sort_values(["Year", "Month_Num"])
    )
    yoy["Year"] = yoy["Year"].astype(str)
    return yoy

def get_product_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg_dict = {"Sales": "sum", "Quantity": "sum", "Order ID": "nunique"}
    if "Profit" in df.columns:
        agg_dict["Profit"] = "sum"

    prod = (
        df.groupby(["Product", "Category"], as_index=False)
        .agg(agg_dict)
        .rename(columns={"Order ID": "Orders"})
        .sort_values("Sales", ascending=False)
    )
    if "Profit" in prod.columns:
        prod["Margin (%)"] = (prod["Profit"] / prod["Sales"] * 100).round(2)
    return prod

def get_category_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg_dict = {"Sales": "sum", "Quantity": "sum", "Order ID": "nunique"}
    if "Profit" in df.columns:
        agg_dict["Profit"] = "sum"

    return (
        df.groupby("Category", as_index=False)
        .agg(agg_dict)
        .rename(columns={"Order ID": "Orders"})
        .sort_values("Sales", ascending=False)
    )

def get_regional_performance(df: pd.DataFrame) -> pd.DataFrame:
    agg_dict = {"Sales": "sum", "Quantity": "sum", "Order ID": "nunique"}
    if "Profit" in df.columns:
        agg_dict["Profit"] = "sum"

    return (
        df.groupby("Region", as_index=False)
        .agg(agg_dict)
        .rename(columns={"Order ID": "Orders"})
        .sort_values("Sales", ascending=False)
    )