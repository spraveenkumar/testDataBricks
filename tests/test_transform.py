import pandas as pd
import pytest
from covid_analysis.transform import filter_country, pivot_and_clean, clean_spark_cols, index_to_col

# Sample dataframe for testing
sample_data = pd.DataFrame({
    "iso_code": ["USA", "IND", "USA"],
    "date": ["2026-01-01", "2026-01-01", "2026-01-02"],
    "indicator": ["Hospital admissions", "Hospital admissions", "ICU patients"],
    "value": ["10", "20", "5"]
})

# Test filter_country
def test_filter_country():
    df_filtered = filter_country(sample_data, country="USA")
    assert all(df_filtered.iso_code == "USA")
    assert len(df_filtered) == 2

# Test pivot_and_clean
def test_pivot_and_clean():
    df_filtered = filter_country(sample_data, "USA")
    df_pivot = pivot_and_clean(df_filtered, fillna=0)
    # Should have one row per date for USA
    assert df_pivot.shape[0] == 2
    # Columns should match indicators
    assert "Hospital admissions" in df_pivot.columns or "ICU patients" in df_pivot.columns

# Test clean_spark_cols
def test_clean_spark_cols():
    df_filtered = filter_country(sample_data, "USA")
    df_pivot = pivot_and_clean(df_filtered, fillna=0)
    df_clean = clean_spark_cols(df_pivot)
    assert all(" " not in col for col in df_clean.columns)

# Test index_to_col
def test_index_to_col():
    df_filtered = filter_country(sample_data, "USA")
    df_pivot = pivot_and_clean(df_filtered, fillna=0)
    df_clean = index_to_col(df_pivot, colname="date_col")
    assert "date_col" in df_clean.columns
    assert all(df_clean["date_col"] == df_clean.index)
