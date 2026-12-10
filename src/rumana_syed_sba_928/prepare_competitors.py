"""Prepare source-grounded competitor metrics for market research."""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data" / "processed"
EVALUATION = ROOT / "results" / "evaluation"
DOCS = ROOT / "docs"

records = []


def add_metric(
    company,
    segment,
    year,
    period_end,
    scope,
    metric,
    value,
    unit,
    source,
    page,
    definition,
    limitation,
    value_type="Reported",
):
    records.append({
        "Company": company,
        "Segment": segment,
        "FiscalYear": year,
        "PeriodEnd": period_end,
        "GeographicScope": scope,
        "Metric": metric,
        "Value": value,
        "Unit": unit,
        "Currency": "USD" if unit == "USD millions" else "N/A",
        "ValueType": value_type,
        "SourceDocument": source,
        "SourcePDFPage": page,
        "Definition": definition,
        "ComparabilityLimitation": limitation,
    })


def prepare_amazon():
    source = "Amazon FY2025 Annual Report"
    values = {
        2023: (231872, 140053),
        2024: (247029, 156146),
        2025: (269287, 172162),
    }

    for year, (online, seller) in values.items():
        add_metric(
            "Amazon", "Online stores", year,
            f"{year}-12-31", "Global",
            "Online stores net sales", online,
            "USD millions", source, "80",
            "Net sales attributed to online stores.",
            "Does not represent total marketplace merchandise value.",
        )

        add_metric(
            "Amazon", "Third-party seller services", year,
            f"{year}-12-31", "Global",
            "Third-party seller services net sales", seller,
            "USD millions", source, "80",
            "Revenue from seller commissions and related services.",
            "Service revenue is not third-party merchandise GMV.",
        )


def prepare_walmart():
    source = "Walmart FY2026 Annual Report"
    values = {
        2024: (65400, 24800, 9900),
        2025: (79300, 29500, 12100),
        2026: (99600, 35800, 15000),
    }

    segments = [
        ("Walmart U.S.", "United States and Puerto Rico"),
        ("Walmart International", "International"),
        ("Sam's Club U.S.", "United States and Puerto Rico"),
    ]

    for year, amounts in values.items():
        for (segment, scope), amount in zip(
            segments, amounts, strict=True
        ):
            add_metric(
                "Walmart", segment, year,
                f"{year}-01-31", scope,
                "E-commerce net sales", amount,
                "USD millions", source, "78-79",
                "Approximate net sales related to e-commerce.",
                "Includes omnichannel activity and rounded disclosures.",
                "Reported approximate",
            )

        add_metric(
            "Walmart", "Combined segments", year,
            f"{year}-01-31", "Global",
            "Combined segment e-commerce net sales",
            sum(amounts), "USD millions", source, "78-79",
            "Sum of disclosed e-commerce net sales across three segments.",
            "Calculated from rounded segment values; not marketplace GMV.",
            "Calculated approximate",
        )


def prepare_target():
    source = "Target FY2025 Annual Report"

    values = {
        2023: ("2024-02-03", 105803, 19400, 18.3, -4.8, 97.4, -3.7),
        2024: ("2025-02-01", 104820, 20500, 19.6, 7.5, 97.6, 0.1),
        2025: ("2026-01-31", 102717, 21100, 20.6, 3.1, 97.6, -2.6),
    }

    for year, values_for_year in values.items():
        (
            period_end, merchandise, digital,
            share, digital_growth, fulfillment,
            comparable_growth,
        ) = values_for_year

        metrics = [
            (
                "Total merchandise sales", merchandise,
                "USD millions", "57",
                "Merchandise sales net of expected returns.",
                "Excludes non-merchandise revenue.",
                "Reported",
            ),
            (
                "Digitally originated merchandise sales", digital,
                "USD millions", "9",
                "Merchandise sales initiated through digital channels.",
                "Rounded disclosure; not total company net sales.",
                "Reported approximate",
            ),
            (
                "Digital share of merchandise sales", share,
                "Percent", "36",
                "Digitally originated share of total merchandise sales.",
                "Company-specific denominator; not market share.",
                "Reported",
            ),
            (
                "Digital comparable sales growth", digital_growth,
                "Percent", "36",
                "Change in digitally originated comparable sales.",
                "Not necessarily equivalent to total digital sales growth.",
                "Reported",
            ),
            (
                "Store fulfillment share", fulfillment,
                "Percent", "36",
                "Share of all merchandise sales fulfilled by stores.",
                "Denominator includes physical and digital purchases.",
                "Reported",
            ),
            (
                "Overall comparable sales growth", comparable_growth,
                "Percent", "36",
                "Change in comparable merchandise sales.",
                "Company-specific comparable sales methodology.",
                "Reported",
            ),
        ]

        for metric, value, unit, page, definition, limitation, kind in metrics:
            add_metric(
                "Target", "Retail operations", year,
                period_end, "United States",
                metric, value, unit, source, page,
                definition, limitation, kind,
            )


def validate(df):
    assert len(df) == 36, "Unexpected number of records"

    assert set(df["Company"]) == {
        "Amazon", "Walmart", "Target"
    }

    assert not df.isna().any().any(), "Missing values"

    assert not df.duplicated(
        subset=["Company", "Segment", "FiscalYear", "Metric"]
    ).any(), "Duplicate metric records"

    pd.to_datetime(df["PeriodEnd"], errors="raise")

    monetary = df[df["Unit"] == "USD millions"]
    assert monetary["Value"].gt(0).all()

    shares = df[df["Metric"].isin([
        "Digital share of merchandise sales",
        "Store fulfillment share",
    ])]
    assert shares["Value"].between(0, 100).all()

    for year in (2024, 2025, 2026):
        walmart = df[
            (df["Company"] == "Walmart")
            & (df["FiscalYear"] == year)
        ]

        segment_total = walmart.loc[
            walmart["Metric"] == "E-commerce net sales",
            "Value",
        ].sum()

        combined = walmart.loc[
            walmart["Segment"] == "Combined segments",
            "Value",
        ].iloc[0]

        assert segment_total == combined

    for year in (2023, 2024, 2025):
        target = df[
            (df["Company"] == "Target")
            & (df["FiscalYear"] == year)
        ].set_index("Metric")["Value"]

        calculated_share = (
            target["Digitally originated merchandise sales"]
            / target["Total merchandise sales"]
            * 100
        )

        reported_share = target[
            "Digital share of merchandise sales"
        ]

        assert abs(calculated_share - reported_share) <= 0.15

    print("All competitor validation checks passed.")


def main():
    records.clear()

    OUTPUT.mkdir(parents=True, exist_ok=True)
    EVALUATION.mkdir(parents=True, exist_ok=True)

    prepare_amazon()
    prepare_walmart()
    prepare_target()

    df = pd.DataFrame(records).sort_values(
        ["Company", "FiscalYear", "Segment", "Metric"]
    )

    validate(df)

    destination = OUTPUT / "competitor_metrics.csv"
    df.to_csv(destination, index=False)

    summary = {
        "total_records": len(df),
        "companies": sorted(df["Company"].unique().tolist()),
        "records_by_company": df["Company"].value_counts().to_dict(),
        "records_by_value_type": df["ValueType"].value_counts().to_dict(),
        "source_documents": sorted(
            df["SourceDocument"].unique().tolist()
        ),
        "validation": {
            "record_count": "Passed",
            "required_fields": "Passed",
            "unique_metric_records": "Passed",
            "period_dates": "Passed",
            "monetary_values": "Passed",
            "percentage_ranges": "Passed",
            "walmart_segment_reconciliation": "Passed",
            "target_digital_share_reconciliation": "Passed",
        },
        "limitations": [
            "Company metrics have different definitions.",
            "Fiscal year labels do not imply identical periods.",
            "Rounded disclosures have limited precision.",
            "Seller services revenue is not marketplace GMV.",
            "Store fulfillment share is not digital-only fulfillment.",
            "These metrics do not establish e-commerce market share.",
        ],
    }

    summary_path = EVALUATION / "competitor_preparation_summary.json"

    summary_path.write_text(
        json.dumps(summary, indent=2),
        encoding="utf-8",
    )

    print(json.dumps(summary, indent=2))
    print("\nLatest available metrics by company:")

    latest = df.groupby("Company")["FiscalYear"].transform("max")

    print(df.loc[
        df["FiscalYear"] == latest,
        ["Company", "FiscalYear", "Segment", "Metric", "Value", "Unit"],
    ].to_string(index=False))

    print(f"\nSaved: {destination}")
    print(f"Saved: {summary_path}")


if __name__ == "__main__":
    main()
