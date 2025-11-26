# Copilot Instructions - Retail Sales Dashboard

## Project Overview
This is a **Streamlit-based retail sales analytics dashboard** analyzing 2023-2025 sales data across Indian regions. The project currently contains:
- `Dashboard.py` - Streamlit application entry point (currently minimal)
- `retail_sales_2023_2025.csv` - Sales dataset with 2000+ transactions

## Architecture & Key Components

### Data Source
- **File**: `retail_sales_2023_2025.csv`
- **Scope**: 3-year retail transaction data (Apr 2023 - Aug 2025)
- **Key Columns**: OrderID, OrderDate, Region, City, Channel (Online/Retail Store/Wholesale), Category, Product, Units, Pricing (UnitPrice, GrossAmount, DiscountPct, NetSales), Cost, Profit, PaymentMethod, CustomerRating, temporal fields (Year, Month, MonthName)
- **Structure**: Transaction-level data with profit calculations pre-computed

### Regional Breakdown
- **Regions**: West, Central, South, North, East (Indian geography)
- **Key Cities**: Mumbai, Delhi, Bangalore, Chennai, Hyderabad, Pune, Kolkata, etc.

### Sales Channels & Categories
- **Channels**: Online, Retail Store, Wholesale
- **Categories**: Electronics, Fashion, Office Supplies, Home & Kitchen
- **Products**: Laptops, Smartphones, Headphones, Watches, T-Shirts, Jeans, Desk Lamps, Water Purifiers, etc.

## Development Workflow

### Setup & Dependencies
```bash
pip install streamlit pandas numpy
```
Streamlit requires Python 3.7+. Development uses hot-reload via `streamlit run`.

### Running the Dashboard
```bash
streamlit run Dashboard.py
```
Access at `http://localhost:8501` by default. Streamlit auto-reloads on file changes.

### Common Patterns

**Data Loading**: Use `@st.cache_data` decorator for CSV reads to avoid reloading on each interaction.

**Filtering**: Implement filters (Region, Channel, Date Range, Category) as sidebar widgets using `st.selectbox()`, `st.multiselect()`, `st.date_input()`.

**Metrics Display**: Use `st.metric()` for KPIs (Total Sales, Profit, Avg Rating). Reference profit columns directly from CSV.

**Visualization**: Leverage pandas + plotly/matplotlib for charts. Common analyses:
- Sales by Region, Channel, Category
- Profit trends over time
- Discount impact on net sales
- Customer rating correlation with product category

## Key Conventions

1. **Column Naming**: Dataset uses PascalCase headers (OrderID, UnitPrice, NetSales, etc.) - preserve when referencing.
2. **Profit Calculation**: Pre-computed in CSV (Profit = NetSales - Cost). Don't recalculate unless needed.
3. **Discount Representation**: Stored as decimal (0.1 = 10%). Apply to GrossAmount to derive DiscountAmount.
4. **Temporal Analysis**: Use Year/Month/MonthName columns for grouping; OrderDate for time-series plots.
5. **Geographic Filtering**: Always filter by Region or City for regional dashboards; include all channels unless specified.

## Dependencies & Integration Points

- **Streamlit** (main framework) - handles UI, caching, session state
- **Pandas** (data manipulation) - CSV parsing, groupby operations
- **Numpy** (optional calculations) - numeric aggregations
- **Plotly/Matplotlib** - visualization library of choice

## Testing & Validation

- Verify data quality: Check for null values in OrderDate, Region, NetSales
- Sample validation: Profit should always equal (NetSales - Cost)
- Filter logic: Ensure cross-filtering between Region/Channel/Category maintains data integrity
