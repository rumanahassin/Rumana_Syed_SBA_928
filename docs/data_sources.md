# SBA 928 - Research Data Sources

Author: Rumana Syed
Project: Enhancing Market Research with AI Prompt Engineering
Organization: NovaInsights Market Research (fictional)
Research snapshot: December 10, 2026

## 1. Research Data Strategy

Three complementary public research source categories were
selected to support evidence-based retail market intelligence.

| Source | Research Focus | Status |
|---|---|---|
| UCI Online Retail II | Consumer and transaction behavior | Prepared |
| U.S. Census Bureau | Retail and e-commerce market trends | Prepared |
| Corporate annual reports | Competitor performance | Prepared |

The datasets remain separate because they represent different
populations, reporting periods, currencies, and metric definitions.

## 2. Source 1: UCI Online Retail II

### Source Provenance

- Dataset: Online Retail II
- Creator: Daqing Chen
- Repository: UCI Machine Learning Repository
- DOI: 10.24432/C5CG6D
- License: Creative Commons Attribution 4.0 International
- Source URL: https://archive.ics.uci.edu/dataset/502/online+retail+ii
- Download URL: https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip
- Acquisition date: 2026-12-09
- Published record count: 1,067,371
- Published coverage: December 2009 to December 2011
- Currency: GBP
- Original archive: data/raw/online_retail_II.zip
- Extracted workbook: data/raw/online_retail_II.xlsx
- Workbook SHA-256:
  bcbe73b35f5b7babf197fb0cb983a11f5d9ff929078d4aa53d171b1f2df2e980

### Worksheets

| Worksheet | Records |
|---|---:|
| Year 2009-2010 | 525,461 |
| Year 2010-2011 | 541,910 |
| Total | 1,067,371 |

### Source Columns

- Invoice
- StockCode
- Description
- Quantity
- InvoiceDate
- Price
- Customer ID
- Country

### Data Profiling Results

| Quality Indicator | Count |
|---|---:|
| Original transaction rows | 1,067,371 |
| Missing customer identifiers | 243,007 |
| Missing product descriptions | 4,382 |
| Exact duplicate rows | 34,335 |
| Cancellation rows | 19,494 |
| Negative quantity rows | 22,950 |
| Zero price rows | 6,202 |
| Negative price rows | 5 |
| Invalid transaction dates | 0 |
| Distinct country labels | 43 |

Quality indicators may overlap and must not be summed
to calculate the number of excluded records.

### Cleaning and Preparation Decisions

- Preserve the original source workbook.
- Exclude cancellations from positive-sale analysis.
- Exclude nonpositive quantities and prices.
- Retain missing customer identifiers for aggregate sales.
- Exclude unidentified customers from customer-frequency analysis.
- Retain missing product descriptions when product codes exist.
- Retain exact duplicate rows in the primary analysis because
  identical rows may represent legitimate repeated transactions.
- Perform a separate deduplicated sensitivity analysis.
- Flag December 2011 as a partially observed month.
- Preserve original country labels.
- Distinguish merchandise from potentially non-merchandise codes.
- Do not publish individual customer identifiers.

Positive transaction value is calculated as quantity multiplied
by unit price for eligible positive-sale records.

This measure is not audited net revenue or profit.

### Prepared Dataset Results

| Metric | Result |
|---|---:|
| Eligible positive-sale rows | 1,041,670 |
| Excluded rows | 25,701 |
| Eligible rows as percentage of original | 97.59% |
| Positive transaction value (GBP) | 20,972,594.57 |
| Deduplicated transaction value (GBP) | 20,476,260.45 |
| Duplicate sensitivity difference (GBP) | 496,334.12 |
| Duplicate sensitivity difference | 2.37% |
| Distinct eligible invoices | 40,077 |
| Distinct eligible product codes | 4,916 |
| Identifiable eligible customers | 5,878 |
| Repeat identifiable customers | 4,255 |
| Repeat identifiable customer share | 72.39% |
| Eligible rows missing customer ID | 236,121 |
| UK share of eligible transaction rows | 92.02% |

Repeat identifiable customers are customers associated with
more than one distinct eligible invoice.

This is an observed purchasing-frequency measure, not a
customer retention rate.

### Research Applications

- Consumer purchasing behavior.
- Product performance and demand indicators.
- Customer purchasing frequency.
- Historical transaction trends.
- Geographic market segmentation.
- Transaction cancellations and returns.
- Data quality and duplicate sensitivity analysis.

### Known Limitations

- Historical data rather than current market conditions.
- Transactions originate from a single UK-based retailer.
- Customers include wholesale purchasers.
- Missing customer identifiers affect customer-level analysis.
- Demographic attributes such as age, gender, and income are absent.
- Geographic representation is heavily concentrated in the UK.
- Product codes may include postage and manual adjustments.
- The dataset does not independently establish competitor performance.
- Observational transactions do not establish causal relationships.

### Validation Status

Source acquisition, workbook checksum, worksheet names,
column schemas, published record count, data profiling,
cleaning, aggregation, and internal reconciliation completed.

### Generated Artifacts

- data/processed/retail_monthly.csv
- data/processed/retail_country.csv
- data/processed/retail_product.csv
- data/processed/retail_customer_frequency.csv
- results/evaluation/retail_data_profile.json
- results/evaluation/retail_preparation_summary.json

## 3. Source 2: U.S. Census Bureau

### Source Provenance

- Publisher: United States Census Bureau
- Publication: Quarterly Retail E-Commerce Sales
- Release: Third Quarter 2026
- Release date: November 19, 2026
- Release identifier: CB26-183
- Acquisition date: December 10, 2026
- Source URL: https://www.census.gov/retail/eCommerce.html
- Currency: USD
- Monetary unit: Millions of USD
- Historical coverage: 1999-Q4 through 2026-Q3

### Downloaded Source Files

Located in data/raw/census/:

- tsadjustedsales.xlsx
- tsnotadjustedsales.xlsx
- 26q3table1.xlsx
- 26q3table2.xlsx
- ec_current.pdf
- explanatory_material.pdf

Source integrity manifest:

docs/census_checksums.sha256

### Prepared Dataset Results

| Metric | Result |
|---|---:|
| Distinct historical quarters | 108 |
| Seasonally adjusted observations | 108 |
| Not seasonally adjusted observations | 108 |
| Total time-series observations | 216 |
| Quarterly release Table 1 records | 10 |
| Sampling uncertainty records | 5 |

Adjusted and unadjusted observations describe the same
underlying quarters and are not independent samples.

### Latest Published Findings

Third quarter 2026, seasonally adjusted:

| Metric | Result |
|---|---:|
| Total retail sales | USD 1,941,858 million |
| E-commerce sales | USD 347,322 million |
| E-commerce share | 17.9% |
| E-commerce quarterly growth | 1.6% |
| E-commerce annual growth | 10.4% |
| Total retail quarterly growth | 1.1% |
| Total retail annual growth | 5.6% |

The third-quarter 2026 estimates are preliminary and may
be revised in subsequent releases.

### Research Applications

- National retail market trends.
- E-commerce growth analysis.
- Historical digital sales penetration.
- Seasonal adjustment interpretation.
- Sampling uncertainty interpretation.
- Market-level strategic decision support.

### Known Limitations

- Represents U.S. retail employer firms within survey scope.
- Does not represent all global e-commerce activity.
- Excludes certain services and nonemployer businesses.
- Estimates are subject to sampling and nonsampling error.
- Preliminary estimates may be revised.
- Monetary estimates are not adjusted for price changes.
- Adjusted and unadjusted observations must remain distinct.
- National aggregate trends do not establish individual
  consumer preferences or demographic behavior.

### Validation Status

Source checksums, workbook extraction, quarter coverage,
duplicate period checks, sales-share reconciliation, and
latest-quarter reconciliation completed.

Detailed survey methodology and uncertainty documentation:

docs/census_methodology.md

### Generated Artifacts

- data/processed/census_ecommerce_quarterly.csv
- data/processed/census_release_table1.csv
- data/processed/census_sampling_uncertainty.csv
- results/evaluation/census_preparation_summary.json

## 4. Source 3: Competitor Financial Disclosures

### Source Provenance

Three publicly available corporate annual reports were selected.

| Company | Report | Fiscal Period End |
|---|---|---|
| Amazon | FY2025 Annual Report | 2025-12-31 |
| Walmart | FY2026 Annual Report | 2026-01-31 |
| Target | FY2025 Annual Report | 2026-01-31 |

Acquisition date: December 10, 2026.

Source URLs, PDF page references, metric definitions,
and extraction methodology are documented in:

docs/competitor_methodology.md

Source integrity manifest:

docs/competitor_checksums.sha256

### Prepared Dataset Results

| Metric | Result |
|---|---:|
| Companies | 3 |
| Annual report pages | 392 |
| Keyword-matched pages | 75 |
| Structured metric records | 36 |
| Amazon records | 6 |
| Walmart records | 12 |
| Target records | 18 |
| Reported values | 21 |
| Reported approximate values | 12 |
| Calculated approximate values | 3 |
| Internal validation checks passed | 8 |

### Research Applications

- Competitor financial performance.
- Within-company historical comparisons.
- Digital retail and omnichannel strategy.
- Fiscal period interpretation.
- Metric definition and denominator analysis.
- Identification of misleading comparisons.
- Evidence-based bias detection.

### Known Limitations

- The three selected companies are not a representative
  statistical sample of the retail industry.
- Financial metrics have different definitions and scopes.
- Fiscal year labels do not imply identical reporting periods.
- Rounded values have limited precision.
- Amazon seller services revenue is not marketplace GMV.
- Walmart e-commerce metrics include omnichannel activity
  and certain related services and arrangements.
- Target store fulfillment share covers all merchandise sales,
  not exclusively digitally originated sales.
- Target FY2023 contained an additional reporting week.
- These disclosures do not establish comparable market shares,
  digital channel profitability, or demographic preferences.

### Validation Status

All source PDF checksums, extraction checks, and eight
internal structured dataset checks completed.

Selected financial values were manually curated from
source disclosures rather than automatically parsed.

Internal reconciliation does not constitute an independent
audit of the underlying corporate financial statements.

### Generated Artifacts

- data/processed/competitor_metrics.csv
- results/evaluation/competitor_preparation_summary.json

## 5. Consolidated Artifact Inventory

### Processed Datasets

| File | Analytical Purpose |
|---|---|
| retail_monthly.csv | Historical transaction trends |
| retail_country.csv | Geographic segmentation |
| retail_product.csv | Product performance |
| retail_customer_frequency.csv | Purchasing frequency |
| census_ecommerce_quarterly.csv | National market trends |
| census_release_table1.csv | Quarterly published estimates |
| census_sampling_uncertainty.csv | Statistical uncertainty |
| competitor_metrics.csv | Competitor financial intelligence |

Total processed CSV datasets: 8.

### Evaluation Artifacts

- retail_data_profile.json
- retail_preparation_summary.json
- census_preparation_summary.json
- competitor_preparation_summary.json

All evaluation artifacts are located in results/evaluation/.

### Preparation Scripts

Located in src/rumana_syed_sba_928/:

- profile_retail.py
- prepare_retail.py
- prepare_census.py
- extract_competitors.py
- prepare_competitors.py

## 6. Cross-Source Research Controls

The three source categories must not be combined into a
single transaction-level or financial dataset.

The following controls apply to AI prompt development:

1. Preserve source identity and reporting periods.
2. Preserve currencies and measurement units.
3. Identify the denominator of percentage metrics.
4. Distinguish reported values from calculated values.
5. Preserve uncertainty and approximate classifications.
6. Distinguish historical evidence from current conditions.
7. Avoid unsupported demographic assumptions.
8. Avoid causal claims from descriptive observations.
9. Explicitly identify hypothetical business scenarios.
10. Acknowledge insufficient evidence when appropriate.

## 7. Bias and Fairness Considerations

| Risk | Mitigation |
|---|---|
| Geographic representation bias | Preserve geographic scope and concentration. |
| Missing-data bias | Document missingness and analysis eligibility. |
| Temporal bias | Preserve observation dates and fiscal periods. |
| Company selection bias | Restrict conclusions to selected companies. |
| Demographic inference bias | Do not infer unavailable demographic attributes. |
| Metric definition bias | Preserve definitions and denominators. |
| False precision | Retain rounding and uncertainty information. |
| Leading prompt bias | Challenge unsupported premises. |
| Confirmation bias | Include contradictory evidence where relevant. |
| Causal inference bias | Separate descriptive and causal claims. |

Hypothetical demographic fairness tests may be developed
using controlled paired scenarios.

Such tests will not be represented as observed demographic
findings from the public research datasets.

## 8. AI Training and Evaluation Strategy

Processed datasets will provide evidence for original
market research prompts and reference answers.

The planned workflow includes:

- Diverse market research prompt categories.
- Multiple prompt variations.
- Source-grounded instruction-response examples.
- Separate training, validation, and held-out test sets.
- Grouped splitting to reduce leakage between paraphrases.
- Original and fine-tuned model comparison.
- Quantitative and qualitative response evaluation.
- Controlled bias detection and mitigation experiments.

Training examples and evaluation results are not yet complete.

No improvement in model accuracy, relevance, or fairness
is claimed before experimental evaluation.

## 9. Reproducibility

Install the locked project dependencies:

    uv sync --locked

Verify the Census and competitor source snapshots:

    sha256sum -c docs/census_checksums.sha256
    sha256sum -c docs/competitor_checksums.sha256

With the required raw source files available, reproduce
the processed datasets from the project root:

    uv run python -m rumana_syed_sba_928.profile_retail
    uv run python -m rumana_syed_sba_928.prepare_retail
    uv run python -m rumana_syed_sba_928.prepare_census
    uv run python -m rumana_syed_sba_928.extract_competitors
    uv run python -m rumana_syed_sba_928.prepare_competitors

The retail profiling and preparation scripts verify the
recorded source workbook checksum.

Checksums establish consistency with the research snapshot,
not independent publisher authentication.

Raw datasets, source PDFs, and extracted full report text
are excluded from Git version control.

## 10. Attribution

Chen, D. (2012). Online Retail II.
UCI Machine Learning Repository.
https://doi.org/10.24432/C5CG6D
Creative Commons Attribution 4.0 International.

United States Census Bureau.
Quarterly Retail E-Commerce Sales, Third Quarter 2026.
https://www.census.gov/retail/eCommerce.html

Amazon.com, Inc. FY2025 Annual Report.

Walmart Inc. FY2026 Annual Report.

Target Corporation FY2025 Annual Report.

NovaInsights Market Research is a fictional educational
organization created for this assignment.

## 11. Preparation Status

Source acquisition: Complete.
Source integrity verification: Complete.
Data profiling: Complete.
Data cleaning and aggregation: Complete.
Competitor metric preparation: Complete.
Source methodology documentation: Complete.
Consolidated automated quality assurance: Complete (45 of 45 tests passed).
Prompt development and model experimentation: Pending.

## 12. Automated Quality Assurance Results

Test date: December 10, 2026
Framework: pytest 9.2.0
Python version: 3.11.18

| Test Category | Passed | Total |
|---|---:|---:|
| Retail preparation | 13 | 13 |
| Competitor preparation | 9 | 9 |
| Processed dataset availability | 8 | 8 |
| Retail reconciliation | 3 | 3 |
| Census validation | 7 | 7 |
| Processed competitor validation | 1 | 1 |
| Evaluation artifact validation | 4 | 4 |
| Total | 45 | 45 |

Initial execution results:

- Tests passed: 45
- Tests failed: 0
- Success rate: 100 percent
- Execution time: 1.62 seconds
- Warnings: 1

The warning occurred during deliberate invalid-date testing.
Pandas could not infer a consistent date format and used
individual date parsing. The invalid transaction was correctly
excluded, and the test passed.

Test suite:
tests/test_data_quality.py

Machine-readable test evidence:
results/evaluation/data_quality_tests.xml

Reproduction command:

    uv run pytest tests/test_data_quality.py -v

These tests establish functionality and internal consistency
for the selected test cases and frozen research datasets.
They do not establish independent source accuracy or
complete software test coverage.
