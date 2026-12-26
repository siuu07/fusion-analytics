from src.data_loader import load_sales_data
from src.analytics import calculate_financials, calculate_kpis, get_product_summary, get_daily_revenue, get_category_summary

df = load_sales_data("data/sales.csv")
df = calculate_financials(df)


kpis = calculate_kpis(df)
print("KPIs:")
print(kpis)

product_summary = get_product_summary(df)
print("Product Summary:")
print(product_summary)

category_summary = get_category_summary(df)
print("Category Summary:")
print(category_summary)

daily_revenue = get_daily_revenue(df)
print("Daily Revenue:")
print(daily_revenue)