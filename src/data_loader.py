
import pandas as pd
import src.validation as validation

def load_sales_data(file_path):
    df = pd.read_csv(file_path)
    validate_data(df)
    return df

#validate schema and data
def validate_data(df):
    validation.validate_schema(df)
    df["date"] = pd.to_datetime(df["date"])
    numeric_cols = ["quantity", "cost_price", "selling_price"]
    df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")
    validation.validate_data(df)