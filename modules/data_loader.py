import pandas as pd

REQUIRED_COLUMNS = ["Order ID", "Order Date", "Product", "Category", "Region", "Quantity"]

def load_sales_data(source) -> pd.DataFrame:
    """Load CSV or Excel sales data from a file path or Streamlit UploadedFile."""
    filename = source if isinstance(source, str) else source.name
    lower_name = filename.lower()

    if lower_name.endswith(".csv"):
        df = pd.read_csv(source)
    elif lower_name.endswith((".xlsx", ".xls")):
        df = pd.read_excel(source, engine="openpyxl")
    else:
        raise ValueError("Unsupported file format. Please upload a CSV or Excel (.xlsx) file.")

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")

    if "Sales" not in df.columns and "Unit Price" not in df.columns:
        raise ValueError("Dataset must contain either a 'Sales' column or a 'Unit Price' column.")

    return df