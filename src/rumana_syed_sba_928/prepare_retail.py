"""Prepare reproducible market research aggregates from UCI retail data."""

import json
from pathlib import Path

import pandas as pd

from rumana_syed_sba_928.profile_retail import (
    EXPECTED_COLUMNS,
    EXPECTED_SHA256,
    EXPECTED_SHEETS,
    INPUT,
    file_checksum,
)


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data" / "processed"
EVALUATION = ROOT / "results" / "evaluation"


def prepare_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize fields and identify eligible positive transactions."""
    df = df.copy()

    df["Invoice"] = df["Invoice"].astype("string").str.strip()
    df["StockCode"] = df["StockCode"].astype("string").str.strip()
    df["Country"] = df["Country"].astype("string").str.strip()
    df["Description"] = df["Description"].astype("string").str.strip()

    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"], errors="coerce"
    )
    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )
    df["Price"] = pd.to_numeric(
        df["Price"], errors="coerce"
    )

    df["Cancelled"] = (
        df["Invoice"].str.upper().str.startswith("C", na=False)
    )

    df["TransactionValue"] = df["Quantity"] * df["Price"]

    df["EligiblePositiveSale"] = (
        ~df["Cancelled"]
        & df["Invoice"].notna()
        & df["InvoiceDate"].notna()
        & df["Quantity"].gt(0)
        & df["Price"].gt(0)
    )

    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype("string")

    return df


def aggregate_sales(
    sales: pd.DataFrame, group_column: str
) -> pd.DataFrame:
    """Aggregate positive transaction activity."""
    result = (
        sales.groupby(group_column, dropna=False)
        .agg(
            TransactionRows=("Invoice", "size"),
            UniqueInvoices=("Invoice", "nunique"),
            Units=("Quantity", "sum"),
            PositiveTransactionValueGBP=("TransactionValue", "sum"),
            IdentifiableCustomers=("Customer ID", "nunique"),
        )
        .reset_index()
    )

    result["PositiveTransactionValueGBP"] = (
        result["PositiveTransactionValueGBP"].round(2)
    )

    return result


def main() -> None:
    """Validate, prepare, aggregate, and export research data."""
    if file_checksum(INPUT) != EXPECTED_SHA256:
        raise ValueError("Original workbook checksum mismatch.")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    EVALUATION.mkdir(parents=True, exist_ok=True)

    frames = []

    with pd.ExcelFile(INPUT, engine="openpyxl") as workbook:
        if workbook.sheet_names != EXPECTED_SHEETS:
            raise ValueError("Unexpected workbook sheets.")

        for sheet in workbook.sheet_names:
            print(f"Reading {sheet}...", flush=True)

            frame = pd.read_excel(
                workbook,
                sheet_name=sheet,
                dtype={
                    "Invoice": "string",
                    "StockCode": "string",
                },
            )

            if frame.columns.tolist() != EXPECTED_COLUMNS:
                raise ValueError(f"Unexpected columns in {sheet}")

            frames.append(frame)

    raw = pd.concat(frames, ignore_index=True)
    del frames

    duplicate_mask = raw.duplicated()

    prepared = prepare_dataframe(raw)

    sales = prepared.loc[
        prepared["EligiblePositiveSale"]
    ].copy()

    deduplicated_sales = prepared.loc[
        prepared["EligiblePositiveSale"] & ~duplicate_mask
    ]

    identified_sales = sales.loc[
        sales["Customer ID"].notna()
    ]

    monthly = aggregate_sales(sales, "Month")
    monthly = monthly.sort_values("Month")

    monthly["PartialCoverageMonth"] = monthly["Month"].isin(
        ["2011-12"]
    )

    country = aggregate_sales(sales, "Country")
    country = country.sort_values(
        "PositiveTransactionValueGBP", ascending=False
    )

    country["TransactionRowSharePct"] = (
        country["TransactionRows"] / len(sales) * 100
    ).round(4)

    product = aggregate_sales(sales, "StockCode")
    product = product.sort_values(
        "PositiveTransactionValueGBP", ascending=False
    )

    product["ProductCodeNote"] = (
        "May include merchandise and non-merchandise codes"
    )

    descriptions = (
        sales.dropna(subset=["Description"])
        .groupby("StockCode")["Description"]
        .agg(lambda values: values.value_counts().index[0])
        .rename("RepresentativeDescription")
        .reset_index()
    )

    product = product.merge(
        descriptions, on="StockCode", how="left"
    )

    customer_frequency = (
        identified_sales.groupby("Customer ID")["Invoice"]
        .nunique()
        .rename("PurchaseInvoices")
    )

    frequency_distribution = (
        customer_frequency.value_counts()
        .sort_index()
        .rename_axis("PurchaseInvoices")
        .reset_index(name="CustomerCount")
    )

    primary_value = float(sales["TransactionValue"].sum())

    deduplicated_value = float(
        deduplicated_sales["TransactionValue"].sum()
    )

    summary = {
        "original_rows": int(len(raw)),
        "eligible_positive_sale_rows": int(len(sales)),
        "excluded_from_positive_sales": int(
            len(raw) - len(sales)
        ),
        "exact_duplicate_rows": int(duplicate_mask.sum()),
        "eligible_duplicate_rows": int(
            len(sales) - len(deduplicated_sales)
        ),
        "cancelled_invoice_rows": int(
            prepared["Cancelled"].sum()
        ),
        "negative_quantity_rows": int(
            prepared["Quantity"].lt(0).sum()
        ),
        "nonpositive_price_rows": int(
            prepared["Price"].le(0).sum()
        ),
        "positive_transaction_value_gbp": round(
            primary_value, 2
        ),
        "deduplicated_positive_value_gbp": round(
            deduplicated_value, 2
        ),
        "duplicate_sensitivity_difference_gbp": round(
            primary_value - deduplicated_value, 2
        ),
        "duplicate_sensitivity_difference_pct": round(
            (primary_value - deduplicated_value)
            / primary_value * 100, 4
        ),
        "positive_sale_unique_invoices": int(
            sales["Invoice"].nunique()
        ),
        "positive_sale_unique_product_codes": int(
            sales["StockCode"].nunique()
        ),
        "positive_sale_identifiable_customers": int(
            identified_sales["Customer ID"].nunique()
        ),
        "positive_sale_missing_customer_id_rows": int(
            sales["Customer ID"].isna().sum()
        ),
        "positive_sale_missing_customer_id_pct": round(
            float(sales["Customer ID"].isna().mean() * 100),
            4,
        ),
        "repeat_identifiable_customers": int(
            customer_frequency.gt(1).sum()
        ),
        "repeat_identifiable_customer_pct": round(
            float(customer_frequency.gt(1).mean() * 100),
            4,
        ),
        "positive_sale_country_labels": int(
            sales["Country"].nunique()
        ),
        "positive_sale_uk_row_share_pct": round(
            float(sales["Country"].eq("United Kingdom").mean()
                  * 100),
            4,
        ),
        "metric_definition": (
            "Quantity multiplied by unit price for eligible "
            "positive, non-cancelled transaction rows. "
            "Not net revenue or profit."
        ),
        "duplicate_policy": (
            "Retained in primary analysis; excluded in "
            "sensitivity analysis."
        ),
        "customer_scope": (
            "Customer frequency metrics include only "
            "identifiable customers."
        ),
    }

    # Validate aggregate row and value reconciliation.
    for name, table in [
        ("monthly", monthly),
        ("country", country),
        ("product", product),
    ]:
        if int(table["TransactionRows"].sum()) != len(sales):
            raise ValueError(f"{name} row reconciliation failed.")

        difference = abs(
            float(table["PositiveTransactionValueGBP"].sum())
            - primary_value
        )

        # Allow cumulative rounding to the nearest penny.
        tolerance = len(table) * 0.005 + 0.01

        if difference > tolerance:
            raise ValueError(
                f"{name} monetary reconciliation failed."
            )

    if frequency_distribution["CustomerCount"].sum() != len(
        customer_frequency
    ):
        raise ValueError("Customer frequency reconciliation failed.")

    monthly.to_csv(OUTPUT / "retail_monthly.csv", index=False)
    country.to_csv(OUTPUT / "retail_country.csv", index=False)
    product.to_csv(OUTPUT / "retail_product.csv", index=False)

    frequency_distribution.to_csv(
        OUTPUT / "retail_customer_frequency.csv",
        index=False,
    )

    (EVALUATION / "retail_preparation_summary.json").write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )

    print("\nDATA PREPARATION SUMMARY")
    print("=" * 60)
    print(json.dumps(summary, indent=2))

    print("\nTOP FIVE MARKETS BY POSITIVE TRANSACTION VALUE")
    print(country.head(5).to_string(index=False))

    print("\nTOP FIVE PRODUCT CODES BY POSITIVE TRANSACTION VALUE")
    print(product.head(5).to_string(index=False))

    print("\nAll aggregate reconciliation checks passed.")
    print(f"Processed datasets saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
