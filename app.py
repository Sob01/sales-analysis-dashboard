import streamlit as st
from modules.data_loader import load_sales_data
from modules.data_cleaning import clean_sales_data
from modules.kpi_calculations import calculate_kpis, generate_insights
from modules.sales_analysis import (
    get_monthly_trends,
    get_yearly_comparison,
    get_product_performance,
    get_category_performance,
    get_regional_performance,
)
from modules.customer_analysis import get_top_customers, get_segment_performance
from modules.visualizations import (
    plot_monthly_trend,
    plot_yoy_comparison,
    plot_top_products,
    plot_category_share,
    plot_regional_performance,
    plot_top_customers,
    plot_segment_share,
)

st.set_page_config(
    page_title="Sales & Revenue Analysis Dashboard",
    page_icon="📊",
    layout="wide",
)

st.title("Sales and Revenue Analysis Dashboard")
st.caption("Interactive business intelligence dashboard built with Python, Pandas, Plotly, and Streamlit.")

# --- Sidebar: Data Upload ---
st.sidebar.header("1. Data Source")
uploaded_file = st.sidebar.file_uploader(
    "Upload Sales CSV or Excel File",
    type=["csv", "xlsx", "xls"],
    help="Leave empty to use the built-in 15,600-row demonstration dataset.",
)

try:
    source = uploaded_file if uploaded_file is not None else "data/sales_dataset.xlsx"
    raw_df = load_sales_data(source)
    df, clean_report = clean_sales_data(raw_df)
except Exception as exc:
    st.error(f"Data loading error: {exc}")
    st.stop()

with st.sidebar.expander("Data Validation Summary"):
    st.write(f"**Loaded Rows:** {clean_report['initial_rows']:,}")
    st.write(f"**Valid Rows:** {clean_report['final_rows']:,}")
    st.write(f"**Duplicates Dropped:** {clean_report['duplicates_removed']:,}")
    st.write(f"**Invalid Dates Dropped:** {clean_report['invalid_dates_removed']:,}")

# --- Sidebar: Interactive Filters ---
st.sidebar.header("2. Filter Data")
min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()
date_range = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

regions = sorted(df["Region"].unique())
selected_regions = st.sidebar.multiselect("Region", options=regions, default=regions)

categories = sorted(df["Category"].unique())
selected_categories = st.sidebar.multiselect("Category", options=categories, default=categories)

segments = sorted(df["Segment"].unique())
selected_segments = st.sidebar.multiselect("Customer Segment", options=segments, default=segments)

products = sorted(df["Product"].unique())
selected_products = st.sidebar.multiselect("Product (Optional)", options=products, default=[])

# Apply Filters
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_df = df[
    (df["Order Date"].dt.date >= start_date)
    & (df["Order Date"].dt.date <= end_date)
    & (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
    & (df["Segment"].isin(selected_segments))
]

if selected_products:
    filtered_df = filtered_df[filtered_df["Product"].isin(selected_products)]

if filtered_df.empty:
    st.warning("No transactions match the selected filter combination. Adjust your filters in the sidebar.")
    st.stop()

# --- Section 1: KPI Cards ---
kpis = calculate_kpis(filtered_df)
st.subheader("Key Performance Indicators")
c1, c2, c3, c4, c5, c6 = st.columns(6)
c1.metric("Total Revenue", f"${kpis['total_revenue']:,.2f}")
c2.metric("Total Profit", f"${kpis['total_profit']:,.2f}" if kpis["has_profit"] else "N/A")
c3.metric("Total Orders", f"{kpis['total_orders']:,}")
c4.metric("Quantity Sold", f"{kpis['total_quantity']:,}")
c5.metric("Avg Order Value", f"${kpis['aov']:,.2f}")
c6.metric("Profit Margin", f"{kpis['profit_margin']:.1f}%" if kpis["has_profit"] else "N/A")

# --- Section 2: Automated Analytical Insights ---
with st.expander("Automated Business Insights", expanded=True):
    for item in generate_insights(filtered_df):
        st.markdown(f"- {item}")

st.divider()

# --- Section 3: Interactive Analytical Modules ---
tab_trends, tab_products, tab_categories, tab_regions, tab_customers = st.tabs(
    ["📈 Sales Trends", "📦 Products", "🗂️ Categories", "🌍 Regions", "👥 Customers"]
)

with tab_trends:
    monthly_df = get_monthly_trends(filtered_df)
    yoy_df = get_yearly_comparison(filtered_df)
    st.plotly_chart(plot_monthly_trend(monthly_df), use_container_width=True)
    st.plotly_chart(plot_yoy_comparison(yoy_df), use_container_width=True)

with tab_products:
    prod_df = get_product_performance(filtered_df)
    st.plotly_chart(plot_top_products(prod_df, top_n=10), use_container_width=True)
    st.dataframe(prod_df, use_container_width=True, hide_index=True)

with tab_categories:
    cat_df = get_category_performance(filtered_df)
    col_left, col_right = st.columns([1, 1])
    with col_left:
        st.plotly_chart(plot_category_share(cat_df), use_container_width=True)
    with col_right:
        st.markdown("### Category Summary")
        st.dataframe(cat_df, use_container_width=True, hide_index=True)

with tab_regions:
    reg_df = get_regional_performance(filtered_df)
    st.plotly_chart(plot_regional_performance(reg_df), use_container_width=True)
    st.dataframe(reg_df, use_container_width=True, hide_index=True)

with tab_customers:
    cust_df = get_top_customers(filtered_df, top_n=10)
    seg_df = get_segment_performance(filtered_df)
    col_c1, col_c2 = st.columns([1.2, 1])
    with col_c1:
        st.plotly_chart(plot_top_customers(cust_df), use_container_width=True)
    with col_c2:
        st.plotly_chart(plot_segment_share(seg_df), use_container_width=True)
    st.markdown("### Top 10 Customers")
    st.dataframe(cust_df, use_container_width=True, hide_index=True)

st.divider()

# --- Section 4: Filtered Dataset Preview & Export ---
st.subheader("Filtered Transaction Records & Export")
st.dataframe(filtered_df.head(100), use_container_width=True, hide_index=True)

csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Data as CSV",
    data=csv_bytes,
    file_name="filtered_sales_report.csv",
    mime="text/csv",
)