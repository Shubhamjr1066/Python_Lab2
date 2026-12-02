"""
business_analysis.py
--------------------
Analyses the Business (sales) dataset with Pandas:
revenue, products, categories, regions, months,
filtering, sorting and frequency analysis.
"""

from src.utils import print_subtitle

HIGH_VALUE_ORDER = 50000   # orders with revenue above this are "high value"
MONTH_ORDER = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]


def sales_overview(sales):
    """Overall business numbers."""
    print_subtitle("Sales Overview")
    print(f"Total orders       : {len(sales)}")
    print(f"Total units sold   : {sales['quantity'].sum():,}")
    print(f"Total revenue      : Rs {sales['revenue'].sum():,}")
    print(f"Average order value: Rs {sales['revenue'].mean():,.2f}")
    print(f"Date range         : {sales['date'].min().date()} to {sales['date'].max().date()}")


def revenue_by_category(sales):
    """Group by category: total revenue, units and share of revenue."""
    print_subtitle("Revenue by Category")
    grouped = sales.groupby("category").agg(
        orders=("order_id", "count"),
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
    ).sort_values("revenue", ascending=False)
    # Percentage share of total revenue.
    grouped["share_%"] = (grouped["revenue"] / grouped["revenue"].sum() * 100).round(2)
    print(grouped.to_string())
    return grouped


def revenue_by_region(sales):
    """Group by region and find the best region."""
    print_subtitle("Revenue by Region")
    grouped = sales.groupby("region").agg(
        orders=("order_id", "count"),
        revenue=("revenue", "sum"),
        avg_order=("revenue", "mean"),
    ).round(2).sort_values("revenue", ascending=False)
    print(grouped.to_string())
    print(f"\nBest region: {grouped.index[0]} (Rs {grouped['revenue'].iloc[0]:,})")
    return grouped


def product_analysis(sales):
    """Revenue and units sold for each product."""
    print_subtitle("Product Performance")
    grouped = sales.groupby("product").agg(
        category=("category", "first"),
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
    ).sort_values("revenue", ascending=False)
    print(grouped.to_string())
    print(f"\nTop product by revenue: {grouped.index[0]}")
    print(f"Top product by units  : {grouped['units'].idxmax()}")
    return grouped


def monthly_sales(sales):
    """Total revenue per month, in calendar order."""
    print_subtitle("Monthly Sales Trend")
    grouped = sales.groupby("month")["revenue"].sum()
    # Put months in calendar order (groupby sorts them alphabetically).
    months_present = [m for m in MONTH_ORDER if m in grouped.index]
    grouped = grouped.reindex(months_present)
    for month, revenue in grouped.items():
        print(f"{month:<10} Rs {revenue:>10,}")
    return grouped


def category_region_table(sales):
    """Pivot table: categories as rows, regions as columns."""
    print_subtitle("Revenue: Category x Region")
    table = sales.pivot_table(index="category", columns="region",
                              values="revenue", aggfunc="sum", fill_value=0)
    print(table.to_string())
    return table


def frequency_analysis(sales):
    """How many orders for each product, category and region."""
    print_subtitle("Frequency Analysis (number of orders)")
    print("Orders per product:")
    print(sales["product"].value_counts().to_string())
    print("\nOrders per category:")
    print(sales["category"].value_counts().to_string())
    print("\nOrders per region:")
    print(sales["region"].value_counts().to_string())


def high_value_orders(sales):
    """Filter orders with revenue above HIGH_VALUE_ORDER."""
    print_subtitle(f"High-Value Orders (revenue > Rs {HIGH_VALUE_ORDER:,})")
    high = sales[sales["revenue"] > HIGH_VALUE_ORDER].sort_values("revenue", ascending=False)
    print(high[["order_id", "product", "region", "quantity", "revenue"]].to_string(index=False))
    print(f"\n{len(high)} high-value orders = Rs {high['revenue'].sum():,} "
          f"({high['revenue'].sum() / sales['revenue'].sum() * 100:.1f}% of total revenue)")
    return high


def filter_sales(sales, column, value):
    """Show only orders where column == value (e.g. region == 'North')."""
    print_subtitle(f"Orders where {column} = {value}")
    filtered = sales[sales[column] == value]
    print(filtered[["order_id", "product", "category", "region", "quantity", "revenue"]]
          .to_string(index=False))
    print(f"\nOrders: {len(filtered)}   Revenue: Rs {filtered['revenue'].sum():,}")
    return filtered


def sort_sales(sales, column, ascending):
    """Sort all orders by any column."""
    order = "lowest first" if ascending else "highest first"
    print_subtitle(f"Orders sorted by {column} ({order})")
    sorted_df = sales.sort_values(column, ascending=ascending)
    print(sorted_df[["order_id", "product", "quantity", "unit_price", "revenue"]]
          .to_string(index=False))
    return sorted_df
