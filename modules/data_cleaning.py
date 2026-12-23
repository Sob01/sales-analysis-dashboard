import pandas as pd

def clean_sales_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Validate types, remove duplicates/invalid records, and engineer date features."""
    cleaned = df.copy()
    initial_rows = len(cleaned)

    # 1. Remove exact duplicate rows
    duplicates_removed = int(cleaned.duplicated().sum())
    cleaned = cleaned.drop_duplicates()

    # 2. Parse Order Date and drop unparseable rows
    cleaned["Order Date"] = pd.to_datetime(cleaned["Order Date"], errors="coerce")
    invalid_dates = int(cleaned["Order Date"].isna().sum())
    cleaned = cleaned.dropna(subset=["Order Date"])

    # 3. Validate numeric columns and remove non-positive quantities
    cleaned["Quantity"] = pd.to_numeric(cleaned["Quantity"], errors="coerce")
    cleaned = cleaned.dropna(subset=["Quantity"])
    cleaned = cleaned[cleaned["Quantity"] > 0]

    # 4. Calculate Sales and Profit if not pre-computed
    if "Sales" not in cleaned.columns:
        cleaned["Unit Price"] = pd.to_numeric(cleaned["Unit Price"], errors="coerce").fillna(0)
        cleaned["Sales"] = (cleaned["Quantity"] * cleaned["Unit Price"]).round(2)
    else:
        cleaned["Sales"] = pd.to_numeric(cleaned["Sales"], errors="coerce").fillna(0)

    if "Profit" not in cleaned.columns and "Cost" in cleaned.columns:
        cleaned["Cost"] = pd.to_numeric(cleaned["Cost"], errors="coerce").fillna(0)
        cleaned["Profit"] = (cleaned["Sales"] - cleaned["Cost"]).round(2)
    elif "Profit" in cleaned.columns:
        cleaned["Profit"] = pd.to_numeric(cleaned["Profit"], errors="coerce").fillna(0)

    # 5. Fill optional categorical columns gracefully
    if "Customer ID" not in cleaned.columns:
        cleaned["Customer ID"] = "Guest"
    else:
        cleaned["Customer ID"] = cleaned["Customer ID"].fillna("Unknown").astype(str)

    if "Segment" not in cleaned.columns:
        cleaned["Segment"] = "Standard"
    else:
        cleaned["Segment"] = cleaned["Segment"].fillna("Standard").astype(str)

    # 6. Feature engineering for time-series analysis
    cleaned["Year"] = cleaned["Order Date"].dt.year
    cleaned["Month"] = cleaned["Order Date"].dt.to_period("M").astype(str)
    cleaned["Month_Num"] = cleaned["Order Date"].dt.month
    cleaned["Month_Name"] = cleaned["Order Date"].dt.strftime("%b")
    cleaned["Quarter"] = "Q" + cleaned["Order Date"].dt.quarter.astype(str)

    report = {
        "initial_rows": initial_rows,
        "final_rows": len(cleaned),
        "duplicates_removed": duplicates_removed,
        "invalid_dates_removed": invalid_dates,
    }
    return cleaned, report