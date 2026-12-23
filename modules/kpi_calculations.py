import pandas as pd

def calculate_kpis(df: pd.DataFrame) -> dict:
    """Compute core sales and profitability KPIs."""
    total_revenue = float(df["Sales"].sum())
    total_orders = int(df["Order ID"].nunique())
    total_quantity = int(df["Quantity"].sum())
    aov = total_revenue / total_orders if total_orders > 0 else 0.0

    has_profit = "Profit" in df.columns
    if has_profit:
        total_profit = float(df["Profit"].sum())
        profit_margin = (total_profit / total_revenue * 100) if total_revenue > 0 else 0.0
    else:
        total_profit = None
        profit_margin = None

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "aov": aov,
        "profit_margin": profit_margin,
        "has_profit": has_profit,
    }

def generate_insights(df: pd.DataFrame) -> list[str]:
    """Generate automated business observations from the filtered dataset."""
    if df.empty:
        return ["No transactions available for the selected filters."]

    insights = []
    total_rev = df["Sales"].sum()

    # 1. Top revenue product
    prod_rev = df.groupby("Product")["Sales"].sum()
    top_prod = prod_rev.idxmax()
    top_prod_share = (prod_rev.max() / total_rev * 100) if total_rev > 0 else 0
    insights.append(
        f"**Top Revenue Product:** `{top_prod}` generated **${prod_rev.max():,.2f}** ({top_prod_share:.1f}% of filtered revenue)."
    )

    # 2. Top region
    reg_rev = df.groupby("Region")["Sales"].sum()
    top_reg = reg_rev.idxmax()
    insights.append(
        f"**Strongest Region:** `{top_reg}` leads regional performance with **${reg_rev.max():,.2f}** in sales."
    )

    # 3. Best category
    if "Profit" in df.columns:
        cat_prof = df.groupby("Category")["Profit"].sum()
        top_cat = cat_prof.idxmax()
        insights.append(
            f"**Most Profitable Category:** `{top_cat}` contributed **${cat_prof.max():,.2f}** in total profit."
        )
    else:
        cat_rev = df.groupby("Category")["Sales"].sum()
        top_cat = cat_rev.idxmax()
        insights.append(
            f"**Leading Category:** `{top_cat}` generated **${cat_rev.max():,.2f}** in revenue."
        )

    # 4. Peak sales month
    month_rev = df.groupby("Month")["Sales"].sum()
    best_month = month_rev.idxmax()
    insights.append(
        f"**Peak Sales Period:** `{best_month}` recorded the highest monthly revenue at **${month_rev.max():,.2f}**."
    )

    # 5. High-revenue, low-margin warning
    if "Profit" in df.columns:
        prod_summary = df.groupby("Product").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
        prod_summary["Margin"] = (prod_summary["Profit"] / prod_summary["Sales"]) * 100
        median_sales = prod_summary["Sales"].median()
        low_margin_stars = prod_summary[
            (prod_summary["Sales"] >= median_sales) & (prod_summary["Margin"] < 15.0)
        ]
        if not low_margin_stars.empty:
            flagged = ", ".join(
                f"{idx} ({row['Margin']:.1f}%)" for idx, row in low_margin_stars.iterrows()
            )
            insights.append(
                f"**Margin Watch:** High-revenue products with tight margins (under 15%): **{flagged}**."
            )

    return insights