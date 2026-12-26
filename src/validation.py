def validate_schema(df):
    required_columns = ["transaction_id", "product", "category", "quantity", "cost_price", "date", "selling_price"]
    for col in required_columns:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
    return True

def validate_data(df):

    if df.duplicated(subset=["transaction_id"]).any():
        raise ValueError("Duplicate transaction IDs found.")
    if df.isnull().values.any():
        raise ValueError("Data contains missing values.")
    if (df["quantity"] <= 0).any():
        raise ValueError("Quantity must be positive.")
    if (df["cost_price"] < 0).any():
        raise ValueError("Cost price must be positive.")
    if (df["selling_price"] <= 0).any():
        raise ValueError("Selling price must be positive.")
    return True