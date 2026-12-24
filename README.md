# Sales and Revenue Analysis Dashboard

An interactive business intelligence and sales analytics dashboard built with **Python, Pandas, NumPy, Plotly, and Streamlit**. It transforms raw sales transaction records into dynamic KPIs, trend visualizations, product/category breakdowns, regional comparisons, customer insights, and exportable reports.

## Key Features
- **Interactive KPI Monitoring:** Tracks Total Revenue, Total Profit, Total Orders, Quantity Sold, Average Order Value (AOV), and Profit Margin (%).
- **Dynamic Multi-Dimensional Filtering:** Filter by Order Date Range, Region, Category, Customer Segment, and Product.
- **5 Analytical Views:**
  - **Sales Trends:** Monthly revenue/profit trajectories and Year-over-Year (YoY) comparisons.
  - **Product Performance:** Top-performing products ranked by revenue, units sold, and profit margin.
  - **Category Analysis:** Revenue share and profitability across product categories.
  - **Regional Sales:** Geographical revenue and profit comparisons.
  - **Customer Analysis:** Top customers by spend, purchase frequency, and segment distribution.
- **Automated Business Insights:** Rule-based summaries highlighting top performers, peak sales periods, and high-revenue/low-margin alerts.
- **CSV / Excel Upload & Filtered Export:** Supports custom `.csv` and `.xlsx` uploads alongside a 15,600-row demonstration dataset (Jan 2024 – Dec 2025) and one-click CSV export.

## Project Structure
```text
sales-analysis-dashboard/
├── app.py                      # Main Streamlit application
├── generate_dataset.py         # Synthetic dataset generator (15,600 transactions)
├── requirements.txt            # Python dependencies
├── data/
│   └── sales_dataset.xlsx      # Demonstration dataset
├── modules/
│   ├── data_loader.py          # CSV/Excel ingestion & column validation
│   ├── data_cleaning.py        # Deduplication, date parsing & feature engineering
│   ├── kpi_calculations.py     # KPI metrics & automated insights engine
│   ├── sales_analysis.py       # Trend, product, category & regional aggregations
│   ├── customer_analysis.py    # Customer spend, frequency & segment metrics
│   └── visualizations.py       # Interactive Plotly chart builders
└── assets/                     # Dashboard screenshots
```

## Screenshots

### KPI Overview
![Dashboard Overview](assets/dashboard_overview.png)

### Monthly Revenue & Profit Trends
![Sales Trends](assets/sales_trends.png)

### Product Performance Analysis
![Product Analysis](assets/product_analysis.png)

## Setup & Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/Sob01/sales-analysis-dashboard.git](https://github.com/Sob01/sales-analysis-dashboard.git)
   cd sales-analysis-dashboard
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   # source venv/bin/activate   # macOS/Linux
   ```
3. Install dependencies and run the dashboard:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```