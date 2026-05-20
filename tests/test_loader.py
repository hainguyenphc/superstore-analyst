import pandas as pd
import pytest
from loader import load


def _write_xlsx(tmp_path, df, name="test.xlsx"):
    path = tmp_path / name
    df.to_excel(path, index=False)
    return str(path)


def _valid_raw():
    return pd.DataFrame([{
        "Row ID": 1, "Order ID": "ORD-0001",
        "Order Date": "2023-01-01", "Ship Date": "2023-01-06",
        "Ship Mode": "Standard Class",
        "Customer ID": "C1", "Customer Name": "Alice",
        "Segment": "Consumer", "Country/Region": "United States",
        "City": "NYC", "State": "NY", "Postal Code": "10001",
        "Region": "East", "Product ID": "P1",
        "Category": "Technology", "Sub-Category": "Phones",
        "Sales": 300.0, "Quantity": 1, "Discount": 0.0, "Profit": 60.0,
    }])


def test_load_returns_dataframe(tmp_path):
    df = load(_write_xlsx(tmp_path, _valid_raw()))
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 1


def test_column_normalization(tmp_path):
    df = load(_write_xlsx(tmp_path, _valid_raw()))
    assert "sub_category"   in df.columns  # "Sub-Category"   → snake_case
    assert "country_region" in df.columns  # "Country/Region" → snake_case
    assert "ship_mode"      in df.columns  # "Ship Mode"      → snake_case
    assert "order_date"     in df.columns  # "Order Date"     → snake_case


def test_whitespace_stripped_from_column_names(tmp_path):
    raw = _valid_raw().rename(columns={"Sub-Category": "  Sub-Category  "})
    df = load(_write_xlsx(tmp_path, raw))
    assert "sub_category" in df.columns


def test_dates_parsed_as_datetime(tmp_path):
    df = load(_write_xlsx(tmp_path, _valid_raw()))
    assert pd.api.types.is_datetime64_any_dtype(df["order_date"])
    assert pd.api.types.is_datetime64_any_dtype(df["ship_date"])


def test_missing_columns_raises_descriptive_error(tmp_path):
    raw = _valid_raw().drop(columns=["Profit", "Discount"])
    with pytest.raises(ValueError, match="Missing required columns"):
        load(_write_xlsx(tmp_path, raw))


def test_missing_columns_error_names_the_columns(tmp_path):
    raw = _valid_raw().drop(columns=["Profit"])
    with pytest.raises(ValueError, match="profit"):
        load(_write_xlsx(tmp_path, raw))


def test_file_not_found_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load(str(tmp_path / "ghost.xlsx"))
