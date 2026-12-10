# Competitor Research Methodology

## 1. Research Objective

Project: SBA 928 - Enhancing Market Research with AI Prompt Engineering
Author: Rumana Syed
Research organization: NovaInsights Market Research (fictional)
Research snapshot: December 10, 2026

The competitor research dataset supports evidence-based market
research prompts, model fine-tuning, response evaluation, and
bias detection within the retail and e-commerce industry.

## 2. Primary Sources

All financial and operational metrics originate from publicly
available corporate annual reports.

### Amazon

- Document: Amazon FY2025 Annual Report
- Fiscal year end: December 31, 2025
- Historical coverage: 2023-2025
- PDF pages: 92
- Primary metric evidence: PDF page 80
- Local source: data/raw/competitors/amazon_fy2025.pdf
- Source URL:
  https://s2.q4cdn.com/299287126/files/doc_financials/2026/ar/Amazon-2025-Annual-Report.pdf

### Walmart

- Document: Walmart FY2026 Annual Report
- Fiscal year end: January 31, 2026
- Historical coverage: FY2024-FY2026
- PDF pages: 209
- Primary metric evidence: PDF pages 78-79
- Local source: data/raw/competitors/walmart_fy2026.pdf
- Source URL:
  https://stock.walmart.com/sec-filings/all-sec-filings/content/0000104169-26-000055/0000104169-26-000055.pdf

### Target

- Document: Target FY2025 Annual Report
- Fiscal year end: January 31, 2026
- Historical coverage: FY2023-FY2025
- PDF pages: 91
- Primary metric evidence: PDF pages 9, 36, and 57
- Local source: data/raw/competitors/target_fy2025.pdf
- Source URL:
  https://corporate.target.com/getmedia/79214b4b-6331-4b1c-b76f-acff121b40f9/2025-Annual-Report-Target-Corporation.pdf

PDF page references use one-based physical PDF page numbering,
which may differ from printed annual report page numbers.

## 3. Source Integrity

The three annual reports were downloaded directly from their
respective corporate report distribution websites.

SHA-256 checksums were recorded in:

docs/competitor_checksums.sha256

The extraction script verified all three source files against
the recorded checksum manifest.

These checksums establish consistency with the downloaded
research snapshot. They do not independently authenticate
the publishers or audit their financial disclosures.

## 4. Extraction Methodology

Python and pypdf were used to extract annual report text.

The extraction process generated complete text files and
keyword-filtered research files.

Keywords targeted online retail, e-commerce, digital sales,
marketplace services, omnichannel operations, and fulfillment.

| Company | Total Pages | Matched Pages | Empty Text Pages |
|---|---:|---:|---:|
| Amazon | 92 | 35 | 1 |
| Walmart | 209 | 30 | 2 |
| Target | 91 | 10 | 2 |
| Total | 392 | 75 | 5 |

Keyword filtering reduced the initial review scope by
approximately 80.87 percent.

This reduction represents the proportion of pages not selected
by keyword matching. It is not a measured improvement in
research accuracy or execution time.

Keyword matching may omit relevant disclosures. PDF extraction
may also distort tables or omit image-based content.

Selected metrics were curated from relevant source disclosures.

## 5. Dataset Structure

The structured dataset contains 36 metric records.

| Company | Records |
|---|---:|
| Amazon | 6 |
| Walmart | 12 |
| Target | 18 |
| Total | 36 |

Each record contains:

- Company
- Segment
- FiscalYear
- PeriodEnd
- GeographicScope
- Metric
- Value
- Unit
- Currency
- ValueType
- SourceDocument
- SourcePDFPage
- Definition
- ComparabilityLimitation

## 6. Value Classification

Three value classifications are used.

Reported:
Values presented directly in source disclosures.

Reported approximate:
Rounded or explicitly approximate source disclosures.

Calculated approximate:
Values calculated from rounded source disclosures.

| Classification | Records |
|---|---:|
| Reported | 21 |
| Reported approximate | 12 |
| Calculated approximate | 3 |

Monetary values are standardized to millions of US dollars.

Percentages retain their original percentage units.

Standardization does not make differently defined metrics
directly comparable or increase their original precision.

## 7. Amazon Metric Definitions

Amazon online stores net sales and third-party seller services
net sales are separate revenue categories.

Third-party seller services include commissions and related
seller services, including fulfillment and shipping services.

Seller services revenue must not be interpreted as the gross
merchandise value of products sold by third-party sellers.

Latest reported metrics:

- Online stores net sales: USD 269,287 million.
- Third-party seller services net sales: USD 172,162 million.

Both metrics relate to fiscal 2025.

## 8. Walmart Metric Definitions

Walmart reports approximate e-commerce-related net sales
across three operating segments.

Latest reported segment values for fiscal 2026:

- Walmart U.S.: USD 99,600 million.
- Walmart International: USD 35,800 million.
- Sam's Club U.S.: USD 15,000 million.

The combined segment value is calculated as:

99,600 + 35,800 + 15,000 = 150,400 million USD.

The combined figure is approximate because the underlying
segment disclosures are rounded.

E-commerce-related net sales include digitally initiated
transactions fulfilled through physical stores and clubs,
as well as certain related services and arrangements.

These values must not be interpreted as exclusively
warehouse-fulfilled online merchandise sales.

## 9. Target Metric Definitions

Target distinguishes the channel where a sale originates
from the channel through which merchandise is fulfilled.

Digitally originated merchandise sales include merchandise
sales initiated through websites and mobile or computer
applications.

Latest fiscal 2025 metrics:

- Total merchandise sales: USD 102,717 million.
- Digitally originated merchandise sales:
  approximately USD 21,100 million.
- Digital share of merchandise sales: 20.6 percent.
- Digital comparable sales growth: 3.1 percent.
- Overall comparable sales growth: -2.6 percent.
- Store fulfillment share: 97.6 percent.

The store fulfillment percentage applies to all merchandise
sales, including purchases originating in physical stores.

It must not be interpreted as the percentage of digital
orders fulfilled by stores.

Comparable sales growth is not necessarily equivalent to
total merchandise sales growth.

Target FY2023 contained 53 weeks, while FY2024 and FY2025
contained 52 weeks. The additional week in FY2023 contributed
approximately USD 1.7 billion to total net sales.

Annual comparisons should acknowledge this difference.

## 10. Cross-Company Comparability

The three companies report different financial measures,
business models, geographic coverage, and fiscal periods.

Amazon FY2025 ended December 31, 2025.

Walmart FY2026 and Target FY2025 both ended January 31, 2026.

Fiscal year labels must not be used alone to determine
whether reporting periods are comparable.

The dataset does not establish:

- Company e-commerce market share.
- Marketplace gross merchandise value.
- Relative profitability of digital channels.
- Customer demographic preferences.
- Causal relationships between digital strategy and growth.
- Identical accounting definitions across companies.

Cross-company comparisons must identify these limitations.

## 11. Data Validation

The preparation script completed eight internal checks:

1. Expected record count.
2. Required field completeness.
3. Unique metric records.
4. Valid fiscal period dates.
5. Positive monetary values.
6. Valid percentage ranges for share metrics.
7. Walmart segment total reconciliation.
8. Target digital share reconciliation.

All eight checks passed during the December 10, 2026 run.

Target digital share reconciliation permits a tolerance
of 0.15 percentage points to accommodate rounded disclosures.

These checks establish internal dataset consistency.
They do not independently audit the source financial reports.

## 12. Bias Detection and Mitigation

| Risk | Mitigation |
|---|---|
| Company selection bias | Limit conclusions to the selected companies. |
| Geographic bias | Preserve the geographic scope of each metric. |
| Temporal bias | Retain fiscal period end dates and period differences. |
| Metric definition bias | Include explicit definitions and limitations. |
| False precision | Preserve approximate value classifications. |
| Leading prompt bias | Challenge unsupported assumptions in prompts. |
| Survivorship bias | Avoid treating three large retailers as the entire industry. |
| Demographic inference bias | Do not infer demographics from corporate sales figures. |
| Confirmation bias | Include evidence that challenges initial assumptions. |
| Causal inference bias | Distinguish descriptive results from causal conclusions. |

The selected companies represent a purposive research sample,
not a statistically representative sample of the retail industry.

## 13. Application to AI Prompt Engineering

The dataset will support prompts involving:

- Competitor performance analysis.
- Within-company historical comparisons.
- Digital retail and omnichannel strategy.
- Metric interpretation and numerical reasoning.
- Identification of misleading business assumptions.
- Recognition of insufficient evidence.
- Geographic and temporal comparability.
- Bias detection and mitigation.

Reference answers will be grounded in source metrics and
documented calculations.

Hypothetical scenarios will be identified explicitly and
will not be presented as observed business outcomes.

## 14. Generated Artifacts

Source integrity manifest:
docs/competitor_checksums.sha256

Extraction script:
src/rumana_syed_sba_928/extract_competitors.py

Preparation script:
src/rumana_syed_sba_928/prepare_competitors.py

Structured dataset:
data/processed/competitor_metrics.csv

Validation summary:
results/evaluation/competitor_preparation_summary.json

Methodology:
docs/competitor_methodology.md

## 15. Reproduction

From the project root, with the required source PDFs
downloaded and project dependencies installed:

    sha256sum -c docs/competitor_checksums.sha256

    uv run python -m rumana_syed_sba_928.extract_competitors

    uv run python -m rumana_syed_sba_928.prepare_competitors

The preparation script uses curated source values rather
than automated financial table parsing.

A new annual report release requires reviewing the source
disclosures, updating the curated values and references,
and rerunning validation.

Raw annual reports and extracted full text are retained
locally and excluded from Git version control.

## 16. Attribution

Amazon.com, Inc. FY2025 Annual Report.

Walmart Inc. FY2026 Annual Report.

Target Corporation FY2025 Annual Report.

All corporate financial disclosures remain attributable
to their respective publishers.

NovaInsights Market Research is a fictional educational
organization created for this assignment.
