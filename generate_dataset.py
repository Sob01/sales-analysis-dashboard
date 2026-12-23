import os
import numpy as np
import pandas as pd

def generate_sales_dataset(output_path: str = "data/sales_dataset.xlsx", seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    n_rows = 15_600
    n_customers = 3_200

    # 1. Exact 24 products across 4 categories (Unit Price, Unit Cost)
    # Includes high-revenue / low-margin items to trigger automated margin alerts
    catalog = [
        # Electronics (6)
        ("Electronics", "27-Inch 4K Monitor", 349.00, 245.00),
        ("Electronics", "Wireless Noise-Canceling Headphones", 199.00, 128.00),
        ("Electronics", "Mechanical Gaming Keyboard", 129.00, 74.00),
        ("Electronics", "USB-C Docking Station", 159.00, 141.00),   # High revenue, tight margin (~11%)
        ("Electronics", "Portable SSD 1TB", 109.00, 68.00),
        ("Electronics", "Ergonomic Wireless Mouse", 59.00, 29.00),
        # Office Supplies (6)
        ("Office Supplies", "Ergonomic Mesh Office Chair", 289.00, 185.00),
        ("Office Supplies", "Standing Desk Converter", 219.00, 195.00), # High revenue, tight margin (~11%)
        ("Office Supplies", "Heavy-Duty Document Shredder", 139.00, 86.00),
        ("Office Supplies", "Whiteboard Magnetic Set", 74.00, 38.00),
        ("Office Supplies", "A4 Copy Paper Box", 42.00, 24.00),
        ("Office Supplies", "Gel Ink Pen Pack (12-ct)", 16.00, 6.50),
        # Home & Living (6)
        ("Home & Living", "Smart Air Purifier", 189.00, 118.00),
        ("Home & Living", "Weighted Knit Throw Blanket", 95.00, 52.00),
        ("Home & Living", "LED Desk Lamp with Wireless Charger", 68.00, 34.00),
        ("Home & Living", "Ceramic Pour-Over Coffee Set", 54.00, 26.00),
        ("Home & Living", "Bamboo Desk Organizer", 39.00, 18.00),
        ("Home & Living", "Insulated Stainless Tumbler", 28.00, 11.50),
        # Accessories (6)
        ("Accessories", "Laptop Backpack 16-Inch", 89.00, 46.00),
        ("Accessories", "Aluminum Laptop Stand", 49.00, 22.00),
        ("Accessories", "Blue-Light Blocking Glasses", 36.00, 13.00),
        ("Accessories", "Travel Tech Pouch", 32.00, 14.00),
        ("Accessories", "Braided Thunderbolt Cable", 29.00, 11.00),
        ("Accessories", "Neoprene Sleeve Case", 24.00, 9.50),
    ]

    # 2. Guarantee all 3,200 unique customers appear at least once, with skewed repeat purchases
    base_customers = [f"CUST-{i:04d}" for i in range(1, n_customers + 1)]
    weights = rng.pareto(a=1.8, size=n_customers) + 0.2
    weights /= weights.sum()
    extra_customers = rng.choice(base_customers, size=n_rows - n_customers, replace=True, p=weights)
    customer_ids = np.concatenate([base_customers, extra_customers])
    rng.shuffle(customer_ids)

    # Consistent segment & primary region per customer
    segments = ["Consumer", "Corporate", "Home Office"]
    regions = ["North", "South", "East", "West", "Central"]
    cust_segment_map = dict(zip(base_customers, rng.choice(segments, size=n_customers, p=[0.52, 0.30, 0.18])))
    cust_region_map = dict(zip(base_customers, rng.choice(regions, size=n_customers, p=[0.24, 0.20, 0.22, 0.21, 0.13])))

    # 3. Dates spanning Jan 1, 2024 – Dec 31, 2025 with realistic Q4 seasonal lift & 2025 growth
    all_dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    month_weights = {
        1: 0.85, 2: 0.82, 3: 0.95, 4: 0.92, 5: 0.98, 6: 1.00,
        7: 0.96, 8: 1.02, 9: 1.08, 10: 1.15, 11: 1.35, 12: 1.45
    }
    date_probs = np.array([
        month_weights[d.month] * (1.12 if d.year == 2025 else 1.0)
        for d in all_dates
    ])
    date_probs /= date_probs.sum()
    order_dates = rng.choice(all_dates, size=n_rows, replace=True, p=date_probs)

    # 4. Group some same-day same-customer rows into multi-item Order IDs
    temp_df = pd.DataFrame({
        "Order Date": pd.to_datetime(order_dates),
        "Customer ID": customer_ids,
    }).sort_values(["Order Date", "Customer ID"]).reset_index(drop=True)

    order_ids = []
    current_order_num = 10001
    for i in range(n_rows):
        if i > 0 and (
            temp_df.loc[i, "Customer ID"] == temp_df.loc[i - 1, "Customer ID"]
            and temp_df.loc[i, "Order Date"] == temp_df.loc[i - 1, "Order Date"]
            and rng.random() < 0.75
        ):
            order_ids.append(f"ORD-{current_order_num}")
        else:
            if i > 0:
                current_order_num += 1
            order_ids.append(f"ORD-{current_order_num}")

    # 5. Sample products, quantities, and financials
    product_indices = rng.integers(0, len(catalog), size=n_rows)
    quantities = rng.choice([1, 2, 3, 4, 5, 6, 8, 10], size=n_rows, p=[0.34, 0.26, 0.16, 0.10, 0.06, 0.04, 0.02, 0.02])

    categories = [catalog[idx][0] for idx in product_indices]
    products = [catalog[idx][1] for idx in product_indices]
    unit_prices = np.array([catalog[idx][2] for idx in product_indices])
    unit_costs = np.array([catalog[idx][3] for idx in product_indices])

    sales = np.round(quantities * unit_prices, 2)
    total_cost = np.round(quantities * unit_costs, 2)
    profit = np.round(sales - total_cost, 2)

    df = pd.DataFrame({
        "Order ID": order_ids,
        "Order Date": temp_df["Order Date"].dt.strftime("%Y-%m-%d"),
        "Customer ID": temp_df["Customer ID"],
        "Segment": temp_df["Customer ID"].map(cust_segment_map),
        "Region": temp_df["Customer ID"].map(cust_region_map),
        "Category": categories,
        "Product": products,
        "Quantity": quantities,
        "Unit Price": unit_prices,
        "Sales": sales,
        "Cost": total_cost,
        "Profit": profit,
    })

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_excel(output_path, index=False, engine="openpyxl")
    return df

if __name__ == "__main__":
    dataset = generate_sales_dataset()
    print(f"Saved: data/sales_dataset.xlsx")
    print(f"Rows: {len(dataset):,} | Unique Orders: {dataset['Order ID'].nunique():,}")
    print(f"Unique Customers: {dataset['Customer ID'].nunique():,} | Unique Products: {dataset['Product'].nunique()}")
    print(f"Date Range: {dataset['Order Date'].min()} to {dataset['Order Date'].max()}")
    print(f"Total Revenue: ${dataset['Sales'].sum():,.2f} | Total Profit: ${dataset['Profit'].sum():,.2f}")