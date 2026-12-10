"""Automated quality tests for SBA 928 research datasets."""

import json
from pathlib import Path

import pandas as pd
import pytest

from rumana_syed_sba_928.prepare_retail import (
    prepare_dataframe,
    aggregate_sales,
)
from rumana_syed_sba_928 import prepare_competitors

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
EVALUATION = ROOT / "results" / "evaluation"


@pytest.fixture
def retail_sample():
    """Synthetic transactions covering normal and invalid inputs."""
    return pd.DataFrame({
        "Invoice": [
            "1001", "C1002", "1003", "1004",
            "1005", "1006", "1007", "1008",
        ],
        "StockCode": ["A"] * 8,
        "Description": ["Test product"] * 8,
        "Quantity": [2, -1, -2, 0, 3, 1, 2, 1],
        "InvoiceDate": ["2011-01-01"] * 8,
        "Price": [10, 10, 10, 10, 0, -5, 10, 5],
        "Customer ID": [
            100, 100, 101, 102, 103, 104, None, 105,
        ],
        "Country": ["United Kingdom"] * 8,
    })


# Retail preparation tests

def test_retail_preserves_original_rows(retail_sample):
    result = prepare_dataframe(retail_sample)
    assert len(result) == 8


def test_retail_cancellation_detection(retail_sample):
    result = prepare_dataframe(retail_sample)
    assert result["Cancelled"].sum() == 1


def test_retail_positive_sale_eligibility(retail_sample):
    result = prepare_dataframe(retail_sample)
    assert result["EligiblePositiveSale"].sum() == 3


def test_retail_excludes_cancelled_transactions(retail_sample):
    result = prepare_dataframe(retail_sample)
    cancelled = result[result["Cancelled"]]
    assert not cancelled["EligiblePositiveSale"].any()


def test_retail_excludes_nonpositive_quantity(retail_sample):
    result = prepare_dataframe(retail_sample)
    invalid = result[result["Quantity"] <= 0]
    assert not invalid["EligiblePositiveSale"].any()


def test_retail_excludes_nonpositive_price(retail_sample):
    result = prepare_dataframe(retail_sample)
    invalid = result[result["Price"] <= 0]
    assert not invalid["EligiblePositiveSale"].any()


def test_retail_retains_missing_customer_for_sales(retail_sample):
    result = prepare_dataframe(retail_sample)
    missing = result[result["Customer ID"].isna()]
    assert missing["EligiblePositiveSale"].all()


def test_retail_transaction_value(retail_sample):
    result = prepare_dataframe(retail_sample)
    eligible = result[result["EligiblePositiveSale"]]
    assert eligible["TransactionValue"].sum() == pytest.approx(45)


def test_retail_invalid_date(retail_sample):
    retail_sample.loc[0, "InvoiceDate"] = "invalid"
    result = prepare_dataframe(retail_sample)
    assert not result.loc[0, "EligiblePositiveSale"]


def test_retail_missing_invoice(retail_sample):
    retail_sample.loc[0, "Invoice"] = None
    result = prepare_dataframe(retail_sample)
    assert not result.loc[0, "EligiblePositiveSale"]


def test_retail_month_extraction(retail_sample):
    result = prepare_dataframe(retail_sample)
    assert result.loc[0, "Month"] == "2011-01"


def test_retail_input_not_modified(retail_sample):
    original = retail_sample.copy(deep=True)
    prepare_dataframe(retail_sample)
    pd.testing.assert_frame_equal(retail_sample, original)


def test_retail_aggregation(retail_sample):
    result = prepare_dataframe(retail_sample)
    eligible = result[result["EligiblePositiveSale"]]
    grouped = aggregate_sales(eligible, "Country")

    assert grouped["TransactionRows"].sum() == 3
    assert grouped["PositiveTransactionValueGBP"].sum() == (
        pytest.approx(45)
    )


# Competitor preparation tests

@pytest.fixture
def competitor_sample():
    prepare_competitors.records.clear()
    prepare_competitors.prepare_amazon()
    prepare_competitors.prepare_walmart()
    prepare_competitors.prepare_target()

    result = pd.DataFrame(prepare_competitors.records)
    prepare_competitors.records.clear()
    return result


def test_competitor_valid_dataset(competitor_sample):
    prepare_competitors.validate(competitor_sample)


def test_competitor_record_count(competitor_sample):
    assert len(competitor_sample) == 36


def test_competitor_missing_record_rejected(competitor_sample):
    with pytest.raises(AssertionError):
        prepare_competitors.validate(competitor_sample.iloc[:-1])


def test_competitor_duplicate_rejected(competitor_sample):
    invalid = competitor_sample.copy()
    invalid.iloc[-1] = invalid.iloc[0]

    with pytest.raises(AssertionError):
        prepare_competitors.validate(invalid)


def test_competitor_missing_value_rejected(competitor_sample):
    invalid = competitor_sample.copy()
    invalid.loc[0, "Definition"] = None

    with pytest.raises(AssertionError):
        prepare_competitors.validate(invalid)


def test_competitor_negative_money_rejected(competitor_sample):
    invalid = competitor_sample.copy()
    index = invalid[invalid["Unit"] == "USD millions"].index[0]
    invalid.loc[index, "Value"] = -100

    with pytest.raises(AssertionError):
        prepare_competitors.validate(invalid)


def test_competitor_invalid_share_rejected(competitor_sample):
    invalid = competitor_sample.copy()
    index = invalid[
        invalid["Metric"] == "Digital share of merchandise sales"
    ].index[0]

    invalid.loc[index, "Value"] = 110

    with pytest.raises(AssertionError):
        prepare_competitors.validate(invalid)


def test_walmart_incorrect_total_rejected(competitor_sample):
    invalid = competitor_sample.copy()
    index = invalid[
        invalid["Segment"] == "Combined segments"
    ].index[0]

    invalid.loc[index, "Value"] += 1000

    with pytest.raises(AssertionError):
        prepare_competitors.validate(invalid)


def test_target_incorrect_share_rejected(competitor_sample):
    invalid = competitor_sample.copy()
    index = invalid[
        invalid["Metric"] == "Digital share of merchandise sales"
    ].index[0]

    invalid.loc[index, "Value"] = 50

    with pytest.raises(AssertionError):
        prepare_competitors.validate(invalid)


# Processed dataset integration tests

@pytest.mark.parametrize("filename", [
    "retail_monthly.csv",
    "retail_country.csv",
    "retail_product.csv",
    "retail_customer_frequency.csv",
    "census_ecommerce_quarterly.csv",
    "census_release_table1.csv",
    "census_sampling_uncertainty.csv",
    "competitor_metrics.csv",
])
def test_processed_dataset_exists(filename):
    path = PROCESSED / filename
    assert path.is_file()
    assert not pd.read_csv(path).empty


@pytest.mark.parametrize("filename", [
    "retail_monthly.csv",
    "retail_country.csv",
    "retail_product.csv",
])
def test_retail_processed_reconciliation(filename):
    df = pd.read_csv(PROCESSED / filename)

    assert df["TransactionRows"].sum() == 1041670
    assert df["PositiveTransactionValueGBP"].sum() == (
        pytest.approx(20972594.57, abs=0.05)
    )


def test_census_time_series_count():
    df = pd.read_csv(
        PROCESSED / "census_ecommerce_quarterly.csv"
    )
    assert len(df) == 216
    assert df["Period"].nunique() == 108


def test_census_adjustment_balance():
    df = pd.read_csv(
        PROCESSED / "census_ecommerce_quarterly.csv"
    )
    assert sorted(df["Adjustment"].value_counts()) == [108, 108]


def test_census_unique_periods():
    df = pd.read_csv(
        PROCESSED / "census_ecommerce_quarterly.csv"
    )
    assert not df.duplicated(
        subset=["Period", "Adjustment"]
    ).any()


def test_census_sales_share_reconciliation():
    df = pd.read_csv(
        PROCESSED / "census_ecommerce_quarterly.csv"
    )

    calculated = (
        df["EcommerceSalesUSDMillions"]
        / df["TotalRetailSalesUSDMillions"]
        * 100
    )

    difference = (
        calculated - df["EcommerceSharePct"]
    ).abs()

    assert difference.le(0.11).all()


def test_census_latest_adjusted_values():
    df = pd.read_csv(
        PROCESSED / "census_ecommerce_quarterly.csv"
    )

    latest = df[df["Period"] == "2026-Q3"]

    assert 347322 in latest["EcommerceSalesUSDMillions"].values
    assert 1941858 in latest["TotalRetailSalesUSDMillions"].values
    assert 17.9 in latest["EcommerceSharePct"].values


def test_census_release_record_count():
    df = pd.read_csv(PROCESSED / "census_release_table1.csv")
    assert len(df) == 10


def test_census_uncertainty_record_count():
    df = pd.read_csv(
        PROCESSED / "census_sampling_uncertainty.csv"
    )
    assert len(df) == 5


def test_processed_competitor_count():
    df = pd.read_csv(
        PROCESSED / "competitor_metrics.csv",
        keep_default_na=False,
    )
    assert len(df) == 36
    prepare_competitors.validate(df)


@pytest.mark.parametrize("filename", [
    "retail_data_profile.json",
    "retail_preparation_summary.json",
    "census_preparation_summary.json",
    "competitor_preparation_summary.json",
])
def test_evaluation_artifact(filename):
    path = EVALUATION / filename
    assert path.is_file()

    content = json.loads(path.read_text(encoding="utf-8"))
    assert isinstance(content, dict)
    assert content
