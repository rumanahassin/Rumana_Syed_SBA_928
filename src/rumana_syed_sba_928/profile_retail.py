"""Profile the original UCI Online Retail II dataset."""

import hashlib
import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data" / "raw" / "online_retail_II.xlsx"
OUTPUT = ROOT / "results" / "evaluation" / "retail_data_profile.json"

EXPECTED_COLUMNS = [
    "Invoice",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "Price",
    "Customer ID",
    "Country",
]

EXPECTED_SHEETS = [
    "Year 2009-2010",
    "Year 2010-2011",
]

PUBLISHED_RECORD_COUNT = 1_067_371

EXPECTED_SHA256 = (
    "bcbe73b35f5b7babf197fb0cb983a11f5"
    "d9ff929078d4aa53d171b1f2df2e980"
)


def file_checksum(path: Path) -> str:
    """Calculate the SHA-256 checksum of a file."""
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def profile_dataframe(df: pd.DataFrame) -> dict:
    """Calculate descriptive data quality metrics."""
    dates = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    quantities = pd.to_numeric(df["Quantity"], errors="coerce")
    prices = pd.to_numeric(df["Price"], errors="coerce")

    invoices = df["Invoice"].astype("string").str.strip()
    countries = df["Country"].astype("string").str.strip()

    cancelled = (
        invoices.str.upper()
        .str.startswith("C", na=False)
    )

    return {
        "rows": int(len(df)),
        "columns": df.columns.tolist(),
        "data_types": {
            column: str(dtype)
            for column, dtype in df.dtypes.items()
        },
        "missing_values": {
            column: int(count)
            for column, count in df.isna().sum().items()
        },
        "missing_percentages": {
            column: round(float(value), 4)
            for column, value in (
                df.isna().mean() * 100
            ).items()
        },
        "exact_duplicate_rows": int(df.duplicated().sum()),
        "cancelled_invoice_rows": int(cancelled.sum()),
        "negative_quantity_rows": int((quantities < 0).sum()),
        "zero_quantity_rows": int((quantities == 0).sum()),
        "negative_price_rows": int((prices < 0).sum()),
        "zero_price_rows": int((prices == 0).sum()),
        "invalid_or_missing_dates": int(dates.isna().sum()),
        "invalid_or_missing_quantities": int(
            quantities.isna().sum()
        ),
        "invalid_or_missing_prices": int(prices.isna().sum()),
        "unique_invoices": int(invoices.nunique()),
        "unique_products": int(df["StockCode"].nunique()),
        "unique_customers": int(df["Customer ID"].nunique()),
        "unique_countries": int(countries.nunique()),
        "earliest_invoice": (
            dates.min().isoformat()
            if dates.notna().any()
            else None
        ),
        "latest_invoice": (
            dates.max().isoformat()
            if dates.notna().any()
            else None
        ),
        "top_10_countries_by_row_count": {
            str(country): int(count)
            for country, count in (
                countries.value_counts().head(10).items()
            )
        },
    }


def main() -> None:
    """Validate and profile both workbook worksheets."""
    if not INPUT.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT}")

    checksum = file_checksum(INPUT)

    if checksum != EXPECTED_SHA256:
        raise ValueError("Dataset checksum does not match.")

    print("Dataset checksum verified.")
    print("Loading workbook. This may take several minutes.")

    frames = []
    sheet_profiles = {}

    with pd.ExcelFile(INPUT, engine="openpyxl") as workbook:
        if workbook.sheet_names != EXPECTED_SHEETS:
            raise ValueError(
                f"Unexpected worksheets: {workbook.sheet_names}"
            )

        for sheet in workbook.sheet_names:
            print(f"Reading worksheet: {sheet}", flush=True)

            frame = pd.read_excel(
                workbook,
                sheet_name=sheet,
                dtype={
                    "Invoice": "string",
                    "StockCode": "string",
                },
            )

            if frame.columns.tolist() != EXPECTED_COLUMNS:
                raise ValueError(
                    f"Unexpected columns in worksheet: {sheet}"
                )

            sheet_profiles[sheet] = profile_dataframe(frame)
            frames.append(frame)

            print(f"Loaded {len(frame):,} records.", flush=True)

    combined = pd.concat(frames, ignore_index=True)

    report = {
        "dataset": "UCI Online Retail II",
        "sha256": checksum,
        "published_record_count": PUBLISHED_RECORD_COUNT,
        "observed_record_count": int(len(combined)),
        "record_count_matches": (
            len(combined) == PUBLISHED_RECORD_COUNT
        ),
        "worksheet_profiles": sheet_profiles,
        "combined_profile": profile_dataframe(combined),
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print("\nDATASET PROFILE")
    print("=" * 60)
    print(json.dumps(report["combined_profile"], indent=2))
    print(
        "\nPublished record count matches:",
        report["record_count_matches"],
    )
    print(f"\nProfile saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
