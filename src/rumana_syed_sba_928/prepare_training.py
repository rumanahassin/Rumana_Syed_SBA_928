"""Build source-grounded supervised fine-tuning datasets."""

import hashlib
import json
import random
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "processed"
OUTPUT = ROOT / "data" / "training"

SEED = 928
rng = random.Random(SEED)

groups = []


def read_csv(name):
    return pd.read_csv(DATA / name, keep_default_na=False)


def add_group(
    group_id, dimension, source, evidence,
    question, answer, limitation, recommendation
):
    groups.append({
        "group_id": group_id,
        "dimension": dimension,
        "source": source,
        "evidence": evidence,
        "question": question,
        "answer": answer,
        "limitation": limitation,
        "recommendation": recommendation,
    })


# 1. Market trends: historical periods outside benchmark.

census = read_csv("census_ecommerce_quarterly.csv")

census = census[
    (census["Adjustment"] == "Adjusted")
    & (census["Year"] >= 2000)
    & (census["Year"] <= 2024)
]

selected = census.sample(n=20, random_state=SEED)

for _, r in selected.iterrows():
    period = r["Period"]
    sales = float(r["EcommerceSalesUSDMillions"])
    total = float(r["TotalRetailSalesUSDMillions"])
    share = float(r["EcommerceSharePct"])

    add_group(
        f"MT-{period}",
        "Market trends",
        "U.S. Census Bureau",
        (
            f"Period: {period}. Seasonally adjusted. "
            f"E-commerce sales: USD {sales:,.0f} million. "
            f"Total retail sales: USD {total:,.0f} million. "
            f"Reported e-commerce share: {share:.1f}%."
        ),
        "Interpret e-commerce penetration for this period.",
        (
            f"In {period}, e-commerce sales were "
            f"USD {sales:,.0f} million, representing "
            f"{share:.1f}% of total retail sales of "
            f"USD {total:,.0f} million."
        ),
        (
            "These are nominal aggregate estimates. "
            "One quarter does not establish a long-term trend "
            "or individual consumer preferences."
        ),
        (
            "Compare consistent historical periods before "
            "making digital channel investment decisions."
        ),
    )


# 2. Product performance: exclude benchmark product codes.

products = read_csv("retail_product.csv")

products = products[
    ~products["StockCode"].astype(str).isin(
        ["22423", "M", "DOT", "85123A", "85099B"]
    )
]

products = products[
    products["StockCode"].astype(str).str.fullmatch(
        r"\d{5}[A-Za-z]?"
    )
    & products["RepresentativeDescription"].ne("")
]

selected = products.sample(n=20, random_state=SEED)

for _, r in selected.iterrows():
    code = str(r["StockCode"])
    description = r["RepresentativeDescription"]
    value = float(r["PositiveTransactionValueGBP"])
    units = int(r["Units"])
    invoices = int(r["UniqueInvoices"])

    add_group(
        f"PP-{code}",
        "Product performance",
        "UCI Online Retail II",
        (
            f"Historical 2009-2011 retailer data. "
            f"Product code: {code}. "
            f"Description: {description}. "
            f"Positive transaction value: GBP {value:,.2f}. "
            f"Units: {units:,}. "
            f"Distinct invoices: {invoices:,}."
        ),
        "Assess the product's historical commercial activity.",
        (
            f"Product {code} recorded GBP {value:,.2f} "
            f"in positive transaction value, with "
            f"{units:,} units across {invoices:,} invoices."
        ),
        (
            "Positive transaction value is not net revenue "
            "or profit. Historical demand may not reflect "
            "current conditions."
        ),
        (
            "Validate merchandise classification, margins, "
            "current demand and stock availability before "
            "making inventory decisions."
        ),
    )


# 3. Geographic segmentation: exclude benchmark countries.

countries = read_csv("retail_country.csv")

countries = countries[
    ~countries["Country"].isin([
        "United Kingdom", "EIRE", "Netherlands",
        "Germany", "France", "Unspecified"
    ])
]

selected = countries.sample(n=20, random_state=SEED)

for _, r in selected.iterrows():
    country = r["Country"]
    value = float(r["PositiveTransactionValueGBP"])
    rows = int(r["TransactionRows"])
    customers = int(r["IdentifiableCustomers"])
    share = float(r["TransactionRowSharePct"])

    add_group(
        f"GS-{country}",
        "Geographic segmentation",
        "UCI Online Retail II",
        (
            f"Historical 2009-2011 retailer data. "
            f"Country label: {country}. "
            f"Positive transaction value: GBP {value:,.2f}. "
            f"Transaction rows: {rows:,}. "
            f"Identifiable customers: {customers:,}. "
            f"Share of eligible rows: {share:.4f}%."
        ),
        "Assess this market as a candidate for further research.",
        (
            f"The {country} country label accounted for "
            f"GBP {value:,.2f} in positive transaction value "
            f"across {rows:,} transaction rows and "
            f"{customers:,} identifiable customers."
        ),
        (
            "The observations describe one historical "
            "retailer, not national market demand. "
            "Nationality and demographic preferences "
            "cannot be inferred."
        ),
        (
            "Investigate current market size, customer "
            "concentration, logistics and local demand."
        ),
    )


# 4. Monthly performance: exclude incomplete periods.

monthly = read_csv("retail_monthly.csv")

monthly = monthly[
    monthly["PartialCoverageMonth"].astype(str)
    .str.lower().eq("false")
]

selected = monthly.sample(n=20, random_state=SEED)

for _, r in selected.iterrows():
    month = r["Month"]
    value = float(r["PositiveTransactionValueGBP"])
    rows = int(r["TransactionRows"])
    invoices = int(r["UniqueInvoices"])

    add_group(
        f"MS-{month}",
        "Monthly sales analysis",
        "UCI Online Retail II",
        (
            f"Historical month: {month}. "
            f"Positive transaction value: GBP {value:,.2f}. "
            f"Transaction rows: {rows:,}. "
            f"Distinct invoices: {invoices:,}."
        ),
        "Summarize monthly commercial performance.",
        (
            f"In {month}, the retailer recorded "
            f"GBP {value:,.2f} in positive transaction "
            f"value from {rows:,} rows and "
            f"{invoices:,} distinct invoices."
        ),
        (
            "Positive transaction value excludes cancellations "
            "and nonpositive transactions. A single month "
            "cannot establish seasonality or profitability."
        ),
        (
            "Compare equivalent months and investigate "
            "inventory, promotions and return activity."
        ),
    )


# 5. Consumer behavior: individual frequency groups.

frequency = read_csv("retail_customer_frequency.csv")

frequency = frequency[
    (frequency["PurchaseInvoices"] >= 2)
    & (frequency["CustomerCount"] >= 2)
]

selected = frequency.sample(n=10, random_state=SEED)

for _, r in selected.iterrows():
    invoices = int(r["PurchaseInvoices"])
    customers = int(r["CustomerCount"])

    add_group(
        f"CB-{invoices}",
        "Consumer behavior",
        "UCI Online Retail II",
        (
            f"Historical 2009-2011 retailer data. "
            f"Customers with exactly {invoices} distinct "
            f"eligible purchase invoices: {customers}."
        ),
        "Interpret this purchasing frequency segment.",
        (
            f"{customers} identifiable customers recorded "
            f"exactly {invoices} distinct eligible purchase "
            "invoices during the observation period."
        ),
        (
            "Purchase frequency is not a retention rate "
            "or evidence of future loyalty. Customers "
            "without identifiers are excluded."
        ),
        (
            "Investigate purchase intervals and test "
            "behavior-based engagement without inferring "
            "demographic characteristics."
        ),
    )


# 6. Competitors: earlier fiscal periods only.

competitors = read_csv("competitor_metrics.csv")

competitors = competitors[
    (competitors["FiscalYear"] <= 2024)
    & (competitors["Unit"] == "USD millions")
]

selected = competitors.sample(n=10, random_state=SEED)

for i, (_, r) in enumerate(selected.iterrows(), 1):
    company = r["Company"]
    year = int(r["FiscalYear"])
    metric = r["Metric"]
    value = float(r["Value"])
    segment = r["Segment"]
    value_type = r["ValueType"]
    definition = r["Definition"]
    limitation = r["ComparabilityLimitation"]

    add_group(
        f"CA-{i:02d}",
        "Competitor analysis",
        r["SourceDocument"],
        (
            f"Company: {company}. Fiscal year: {year}. "
            f"Period end: {r['PeriodEnd']}. "
            f"Segment/category: {segment}. "
            f"Geographic scope: {r['GeographicScope']}. "
            f"Metric: {metric}. "
            f"Value: USD {value:,.0f} million. "
            f"Value type: {value_type}. "
            f"Definition: {definition}. "
            f"Comparability limitation: {limitation}."
        ),
        "Interpret this competitor disclosure for retail strategy.",
        (
            f"{company}, FY{year}, disclosed or supports "
            f"a calculated value of USD {value:,.0f} million "
            f"for {metric} ({segment}). "
            f"Classification: {value_type}. "
            f"{definition}"
        ),
        (
            f"{limitation} "
            "Different fiscal periods, scopes and definitions "
            "limit cross-company comparisons."
        ),
        (
            "Use the disclosure to identify strategic "
            "research opportunities rather than unsupported "
            "market-share rankings."
        ),
    )


# Create two instruction variations per underlying group.

def make_examples(group):
    examples = []

    instructions = [
        (
            "Act as a market research analyst. "
            "Answer the question using only the evidence. "
            "Include findings, limitations and recommendations."
        ),
        (
            "Prepare a concise executive research briefing. "
            "Use the supplied figures, explain their meaning, "
            "identify potential bias or unsupported assumptions, "
            "and recommend an appropriate next step."
        ),
    ]

    for version, instruction in enumerate(instructions, 1):
        prompt = (
            f"{instruction}\n\n"
            f"Question: {group['question']}\n"
            f"Source: {group['source']}\n"
            f"Evidence: {group['evidence']}"
        )

        response = (
            f"Finding: {group['answer']}\n"
            f"Limitations: {group['limitation']}\n"
            f"Recommendation: {group['recommendation']}"
        )

        examples.append({
            "id": f"{group['group_id']}-V{version}",
            "group_id": group["group_id"],
            "dimension": group["dimension"],
            "source": group["source"],
            "messages": [
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": response},
            ],
        })

    return examples


# Stratified group-level split.

splits = {
    "train": [],
    "validation": [],
    "test": [],
}

dimensions = sorted({g["dimension"] for g in groups})
small_group_index = 0

for dimension in dimensions:
    subset = [
        g for g in groups
        if g["dimension"] == dimension
    ]

    rng.shuffle(subset)

    if len(subset) == 20:
        train_count = 14
        validation_count = 3
    elif len(subset) == 10:
        train_count = 7
        validation_count = (
            1 if small_group_index == 0 else 2
        )
        small_group_index += 1
    else:
        raise ValueError("Unexpected group count")

    partitions = {
        "train": subset[:train_count],
        "validation": subset[
            train_count:train_count + validation_count
        ],
        "test": subset[
            train_count + validation_count:
        ],
    }

    for split, partition in partitions.items():
        for group in partition:
            splits[split].extend(make_examples(group))


# Validate split integrity.

assert len(groups) == 100
assert len({g["group_id"] for g in groups}) == 100

assert len(splits["train"]) == 140
assert len(splits["validation"]) == 30
assert len(splits["test"]) == 30

group_sets = {
    name: {r["group_id"] for r in rows}
    for name, rows in splits.items()
}

assert not group_sets["train"] & group_sets["validation"]
assert not group_sets["train"] & group_sets["test"]
assert not group_sets["validation"] & group_sets["test"]

all_rows = [
    row for rows in splits.values() for row in rows
]

assert len({r["id"] for r in all_rows}) == 200

assert len({
    r["messages"][0]["content"] for r in all_rows
}) == 200

OUTPUT.mkdir(parents=True, exist_ok=True)

summary = {
    "seed": SEED,
    "total_groups": len(groups),
    "total_examples": len(all_rows),
    "group_overlap": 0,
    "reference_method": (
        "Deterministic source-derived numerical facts "
        "with templated analytical guidance"
    ),
    "splits": {},
}

for name, rows in splits.items():
    rng.shuffle(rows)

    path = OUTPUT / f"{name}.jsonl"

    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(
                json.dumps(row, ensure_ascii=False) + "\n"
            )

    summary["splits"][name] = {
        "examples": len(rows),
        "groups": len(group_sets[name]),
        "sha256": hashlib.sha256(
            path.read_bytes()
        ).hexdigest(),
        "dimensions": {
            dimension: sum(
                r["dimension"] == dimension for r in rows
            )
            for dimension in dimensions
        },
    }

    print(f"{name}: {len(rows)} examples saved")

(OUTPUT / "dataset_summary.json").write_text(
    json.dumps(summary, indent=2),
    encoding="utf-8",
)

print(json.dumps(summary, indent=2))
print("All dataset validation checks passed.")
