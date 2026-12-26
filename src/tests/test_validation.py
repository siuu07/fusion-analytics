import pytest
import pandas as pd
import src.validation as validate
import src.data_loader as data_loader

def test_valid_schema():
    df = pd.DataFrame(columns=["transaction_id", "product", "category", "quantity", "cost_price", "date", "selling_price"])
    assert validate.validate_schema(df) == True

def test_missing_column():
    df = pd.DataFrame(columns=["transaction_id", "product", "category", "quantity", "cost_price", "date"])
    with pytest.raises(ValueError):
        validate.validate_schema(df)

def test_duplicate_transaction_id():
    df = pd.DataFrame({
        "transaction_id": [1, 2, 2],
        "product": ["A", "B", "B"],
        "category": ["X", "Y", "Y"],
        "quantity": [1, 2, 2],
        "cost_price": [100, 200, 200],
        "date": pd.to_datetime(["2023-01-01", "2023-01-02", "2023-01-02"]),
        "selling_price": [150, 250, 250]
    })
    with pytest.raises(ValueError, match="Duplicate transaction IDs found."):
        validate.validate_data(df)

def test_negative_quantity():
    df = pd.DataFrame({
        "transaction_id": [1, 2, 3],
        "product": ["A", "B", "C"],
        "category": ["X", "Y", "Z"],
        "quantity": [-1, 2, 3],
        "cost_price": [100, 200, 300],
        "date": pd.to_datetime(["2023-01-01", "2023-01-02", "2023-01-03"]),
        "selling_price": [150, 250, 350]
    })
    with pytest.raises(ValueError, match="Quantity must be positive."):
        validate.validate_data(df)

def test_invalid_selling_price():
    df = pd.DataFrame({
        "transaction_id": [1, 2, 3],
        "product": ["A", "B", "C"],
        "category": ["X", "Y", "Z"],
        "quantity": [1, 2, 3],
        "cost_price": [100, 200, 300],
        "date": pd.to_datetime(["2023-01-01", "2023-01-02", "2023-01-03"]),
        "selling_price": [0, 250, 250]
    })
    with pytest.raises(ValueError, match="Selling price must be positive."):
        validate.validate_data(df)

#For the final test, exercise the numeric conversion and validation pipeline, not just the validation function in isolation.
def test_numeric_conversion_and_validation():
    df = pd.DataFrame({
        "transaction_id": [1, 2, 3],
        "product": ["A", "B", "C"],
        "category": ["X", "Y", "Z"],
        "quantity": [1, 2, 3],
        "cost_price": [100, 200, 300],
        "date": pd.to_datetime(["2023-01-01", "2023-01-02", "2023-01-03"]),
        "selling_price": ["invalid", 250, 250]
    })
    with pytest.raises(ValueError):
        data_loader.validate_data(df)