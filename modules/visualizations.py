import plotly.express as px
import pandas as pd

def plot_monthly_trend(monthly_df: pd.DataFrame):
    y_cols = ["Sales", "Profit"] if "Profit" in monthly_df.columns else ["Sales"]
    fig = px.line(
        monthly_df,
        x="Month",
        y=y_cols,
        markers=True,
        title="Monthly Revenue & Profit Trend",
        labels={"value": "Amount ($)", "variable": "Metric"},
    )
    fig.update_layout(hovermode="x unified", xaxis_tickangle=-45)
    return fig

def plot_yoy_comparison(yoy_df: pd.DataFrame):
    fig = px.line(
        yoy_df,
        x="Month_Name",
        y="Sales",
        color="Year",
        markers=True,
        title="Year-over-Year Monthly Revenue Comparison",
        labels={"Month_Name": "Month", "Sales": "Revenue ($)"},
    )
    fig.update_layout(hovermode="x unified")
    return fig

def plot_top_products(prod_df: pd.DataFrame, top_n: int = 10):
    top_df = prod_df.head(top_n).sort_values("Sales", ascending=True)
    fig = px.bar(
        top_df,
        x="Sales",
        y="Product",
        color="Category",
        orientation="h",
        title=f"Top {min(top_n, len(top_df))} Products by Revenue",
        labels={"Sales": "Revenue ($)"},
        text_auto=".2s",
    )
    return fig

def plot_category_share(cat_df: pd.DataFrame):
    fig = px.pie(
        cat_df,
        names="Category",
        values="Sales",
        hole=0.45,
        title="Revenue Share by Product Category",
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    return fig

def plot_regional_performance(reg_df: pd.DataFrame):
    y_cols = ["Sales", "Profit"] if "Profit" in reg_df.columns else ["Sales"]
    fig = px.bar(
        reg_df,
        x="Region",
        y=y_cols,
        barmode="group",
        title="Regional Sales & Profitability Comparison",
        labels={"value": "Amount ($)", "variable": "Metric"},
        text_auto=".2s",
    )
    return fig

def plot_top_customers(cust_df: pd.DataFrame):
    ordered = cust_df.sort_values("Sales", ascending=True)
    fig = px.bar(
        ordered,
        x="Sales",
        y="Customer ID",
        color="Segment",
        orientation="h",
        title="Top Customers by Total Spend",
        labels={"Sales": "Total Spend ($)"},
        text_auto=".2s",
    )
    return fig

def plot_segment_share(seg_df: pd.DataFrame):
    fig = px.pie(
        seg_df,
        names="Segment",
        values="Sales",
        hole=0.45,
        title="Revenue Contribution by Customer Segment",
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    return fig