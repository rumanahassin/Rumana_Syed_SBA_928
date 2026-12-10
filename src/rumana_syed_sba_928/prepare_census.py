"""Extract and validate official Census e-commerce estimates."""

import json
import re
from pathlib import Path

import pandas as pd

from rumana_syed_sba_928.profile_retail import file_checksum


ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw" / "census"
OUTPUT = ROOT / "data" / "processed"
EVALUATION = ROOT / "results" / "evaluation"

MANIFEST = ROOT / "docs" / "census_checksums.sha256"

QUARTER_PATTERN = re.compile(
    r"^(1st|2nd|3rd|4th)\s+quarter\s+(\d{4})"
    r"\s*(?:\(([^)]+)\))?$",
    re.IGNORECASE,
)

SALES_COLUMNS = [
    "TotalRetailSalesUSDMillions",
    "EcommerceSalesUSDMillions",
    "EcommerceSharePct",
    "TotalRetailQoQPct",
    "EcommerceQoQPct",
    "TotalRetailYoYPct",
    "EcommerceYoYPct",
]

UNCERTAINTY_COLUMNS = [
    "TotalRetailCVPct",
    "EcommerceCVPct",
    "EcommerceShareSE",
    "TotalRetailQoQSE",
    "EcommerceQoQSE",
    "TotalRetailYoYSE",
    "EcommerceYoYSE",
]


def verify_checksums() -> None:
    """Verify downloaded source files against the local manifest."""
    lines = MANIFEST.read_text(encoding="utf-8").splitlines()

    if len(lines) != 6:
        raise ValueError("Expected six Census source files.")

    for line in lines:
        expected, filename = line.split(maxsplit=1)
        path = ROOT / filename.lstrip("*")

        if file_checksum(path) != expected:
            raise ValueError(f"Checksum mismatch: {path.name}")

    print("All six Census source checksums verified.")


def extract_quarters(
    filename: str,
    sheet: str,
    columns: list[str],
    adjustment: str,
) -> pd.DataFrame:
    """Extract quarterly observations from an official workbook."""
    raw = pd.read_excel(
        RAW / filename,
        sheet_name=sheet,
        header=None,
        engine="openpyxl",
    )

    records = []
    current_adjustment = adjustment

    for row in raw.itertuples(index=False, name=None):
        label = str(row[1]).strip()
        normalized = label.lower()

        if normalized.startswith("adjusted"):
            current_adjustment = "Adjusted"
            continue

        if normalized.startswith("not adjusted"):
            current_adjustment = "Not Adjusted"
            continue

        match = QUARTER_PATTERN.fullmatch(label)

        if not match:
            continue

        ordinal, year, status = match.groups()
        quarter = int(ordinal[0])

        record = {
            "Year": int(year),
            "Quarter": quarter,
            "Period": f"{year}-Q{quarter}",
            "EstimateStatus": status or "Not marked preliminary",
            "Adjustment": current_adjustment,
            "SourceFile": filename,
        }

        for column, value in zip(columns, row[2:9], strict=True):
            record[column] = pd.to_numeric(
                value, errors="coerce"
            )

        records.append(record)

    if not records:
        raise ValueError(f"No quarterly records in {filename}")

    result = pd.DataFrame(records)

    if result.duplicated(["Period", "Adjustment"]).any():
        raise ValueError(f"Duplicate quarterly records: {filename}")

    return result.sort_values(
        ["Year", "Quarter", "Adjustment"]
    ).reset_index(drop=True)


def validate_sales(df: pd.DataFrame) -> None:
    """Validate essential sales measures and reported shares."""
    required = [
        "TotalRetailSalesUSDMillions",
        "EcommerceSalesUSDMillions",
        "EcommerceSharePct",
    ]

    if df[required].isna().any().any():
        raise ValueError("Missing essential Census sales values.")

    if df[required].le(0).any().any():
        raise ValueError("Nonpositive Census sales values.")

    calculated_share = (
        df["EcommerceSalesUSDMillions"]
        / df["TotalRetailSalesUSDMillions"] * 100
    )

    difference = (
        calculated_share - df["EcommerceSharePct"]
    ).abs()

    if difference.gt(0.11).any():
        raise ValueError("Reported retail share validation failed.")


def main() -> None:
    """Prepare and validate Census research outputs."""
    verify_checksums()

    adjusted = extract_quarters(
        "tsadjustedsales.xlsx",
        "Time Series Adjusted",
        SALES_COLUMNS,
        "Adjusted",
    )

    unadjusted = extract_quarters(
        "tsnotadjustedsales.xlsx",
        "Time Series Not Adjusted",
        SALES_COLUMNS,
        "Not Adjusted",
    )

    quarterly = extract_quarters(
        "26q3table1.xlsx",
        "Table 1",
        SALES_COLUMNS,
        "Unspecified",
    )

    uncertainty = extract_quarters(
        "26q3table2.xlsx",
        "Table 2",
        UNCERTAINTY_COLUMNS,
        "See source methodology",
    )

    validate_sales(adjusted)
    validate_sales(unadjusted)
    validate_sales(quarterly)

    historical = pd.concat(
        [adjusted, unadjusted],
        ignore_index=True,
    ).sort_values(["Year", "Quarter", "Adjustment"])

    if set(adjusted["Period"]) != set(unadjusted["Period"]):
        raise ValueError("Historical reporting periods differ.")

    latest = historical.loc[
        historical["Period"].eq("2026-Q3")
        & historical["Adjustment"].eq("Adjusted")
    ]

    official = quarterly.loc[
        quarterly["Period"].eq("2026-Q3")
        & quarterly["Adjustment"].eq("Adjusted")
    ]

    if len(latest) != 1 or len(official) != 1:
        raise ValueError("Expected one adjusted Q3 2026 record.")

    pd.testing.assert_series_equal(
        latest[SALES_COLUMNS].iloc[0],
        official[SALES_COLUMNS].iloc[0],
        check_names=False,
        check_dtype=False,
    )

    OUTPUT.mkdir(parents=True, exist_ok=True)
    EVALUATION.mkdir(parents=True, exist_ok=True)

    historical.to_csv(
        OUTPUT / "census_ecommerce_quarterly.csv",
        index=False,
    )

    quarterly.to_csv(
        OUTPUT / "census_release_table1.csv",
        index=False,
    )

    uncertainty.to_csv(
        OUTPUT / "census_sampling_uncertainty.csv",
        index=False,
    )

    summary = {
        "source": "U.S. Census Bureau",
        "release_snapshot": "2026-Q3",
        "currency": "USD",
        "sales_units": "Millions of USD",
        "adjusted_observations": len(adjusted),
        "unadjusted_observations": len(unadjusted),
        "earliest_period": adjusted["Period"].iloc[0],
        "latest_period": adjusted["Period"].iloc[-1],
        "quarterly_release_records": len(quarterly),
        "sampling_uncertainty_records": len(uncertainty),
        "latest_adjusted_estimate": latest.iloc[0].to_dict(),
        "checksum_validation": "Passed",
        "sales_share_validation": "Passed",
        "latest_release_reconciliation": "Passed",
        "limitations": [
            "Nominal monetary estimates, not inflation-adjusted.",
            "Preliminary estimates may be revised.",
            "Adjusted and unadjusted series must remain distinct.",
            "Sampling variability affects estimate precision.",
            "Missing historical growth values are not zero.",
        ],
    }

    (EVALUATION / "census_preparation_summary.json").write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )

    print("\nCENSUS DATA PREPARATION SUMMARY")
    print("=" * 60)
    print(json.dumps(summary, indent=2))

    print("\nLATEST SEVEN ADJUSTED QUARTERS")
    print(adjusted.tail(7).to_string(index=False))

    print("\nAll Census validation checks passed.")


if __name__ == "__main__":
    main()
