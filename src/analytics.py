def calculate_financials(df):
    df = df.copy()
    df["revenue"] = df["quantity"] * df["selling_price"]
    df["total_cost"] = df["quantity"] * df["cost_price"]
    df["gross_profit"] = df["revenue"] - df["total_cost"]
    df["gross_margin"] = df["gross_profit"] / df["revenue"] * 100
    return df

def calculate_kpis(df):
    kpis ={}
    kpis["total_revenue"] = df["revenue"].sum()
    kpis["total_cost"] = df["total_cost"].sum()
    kpis["total_gross_profit"] = df["gross_profit"].sum()
    kpis["total_units_sold"] = df["quantity"].sum()
    kpis["average_transaction_revenue"] = df["revenue"].mean()
    kpis["overall_gross_margin"] = kpis["total_gross_profit"] / kpis["total_revenue"] * 100
    return kpis

def get_product_summary(df):
    product_summary = df.groupby("product")[["revenue", "gross_profit", "quantity","cost_price"]].sum().reset_index()
    product_summary["gross_margin"] = product_summary["gross_profit"] / product_summary["revenue"] * 100
    product_summary["revenue_contribution"] = product_summary["revenue"] / product_summary["revenue"].sum() * 100
    return product_summary

def get_category_summary(df):
    category_summary = df.groupby("category")[["revenue", "gross_profit", "quantity","cost_price","total_cost"]].sum().reset_index()
    category_summary["gross_margin"] = category_summary["gross_profit"] / category_summary["revenue"] * 100
    return category_summary

def get_daily_revenue(df):
    daily_revenue = df.groupby("date")[["revenue"]].sum().reset_index().sort_values(by="date")
    return daily_revenue

