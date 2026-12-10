# U.S. Census Bureau E-Commerce Research Methodology

## 1. Research Context

Project: NovaInsights Market Research
Assignment: SBA 928
Author: Rumana Syed
Research snapshot: Q3 2026
Acquisition date: December 9, 2026

The Census dataset provides national retail e-commerce
market intelligence for AI prompt engineering,
fine-tuning, comparative evaluation, and bias analysis.

## 2. Official Sources

Primary source:
Quarterly Retail E-Commerce Sales, Q3 2026
Release number: CB26-183
Publication date: November 19, 2026

https://www.census.gov/retail/mrts/www/data/pdf/ec_current.pdf

Supporting source:
Introduction of the United States Census Bureau's
New Supplemental Quarterly E-Commerce Data Product

https://www.census.gov/retail/mrts/www/explanatory_material.pdf

Source landing page:
https://www.census.gov/retail/eCommerce.html

Local source integrity records:
docs/census_checksums.sha256

## 3. Dataset Coverage

- Geography: United States.
- Historical coverage: Q4 1999 through Q3 2026.
- Historical quarterly periods: 108.
- Seasonally adjusted observations: 108.
- Unadjusted observations: 108.
- Combined historical observations: 216.
- Quarterly release records: 10.
- Sampling uncertainty records: 5.
- Currency: USD.
- Monetary reporting units: Millions of USD.

Adjusted and unadjusted observations represent
alternative estimates for the same reporting periods,
not independent observations.

## 4. E-Commerce Definition

E-commerce includes transactions where orders or
transaction terms are established through electronic
systems, including websites, mobile devices, email,
extranets, and electronic data interchange.

Payment does not necessarily occur online.

E-commerce sales are included within total retail sales
and must not be added to total retail sales.

## 5. Sampling and Estimation

The Monthly Retail Trade Survey uses stratified simple
random sampling of approximately 10,800 retail firms.

Weighted and benchmarked estimates represent a
population of more than two million retail firms.

Missing responses are imputed using comparable
responding firms or historical company performance.

Quarterly estimates are calculated by summing
benchmarked monthly estimates.

The Q3 2026 release reports that responding firms
account for approximately:

- 69 percent of estimated e-commerce sales.
- 66 percent of estimated total retail sales.

These are contributions to estimated sales, not
firm-level response rates.

The supplemental methodology document reports
approximately 70 percent and 69 percent, respectively.

The latest quarterly release is prioritized for the
current research snapshot.

## 6. Population and Industry Coverage

The quarterly estimates cover retail employer firms.

Nonemployer businesses were removed from the
historical time series following the April 2025
annual revision.

Excluded activities include:

- Food services.
- Online travel services.
- Financial brokers and dealers.
- Ticket sales agencies.

The estimates do not represent the entire digital
economy or every form of online commercial activity.

Nonstore retail classifications are not synonymous
with all e-commerce activity.

## 7. Seasonal Adjustment

The Census Bureau uses X-13ARIMA-SEATS to derive
seasonally adjusted quarterly e-commerce estimates.

Seasonal adjustment is an approximation based on
current and historical observations.

Total retail estimates also account for trading-day
differences and moving holidays.

Neither adjusted nor unadjusted estimates are
adjusted for inflation.

Nominal sales growth does not independently
establish growth in purchasing volume.

Adjusted and unadjusted series must remain separate.

## 8. Verified Q3 2026 Findings

Seasonally adjusted:

- Total retail sales: USD 1,941,858 million.
- E-commerce sales: USD 347,322 million.
- E-commerce share: 17.9 percent.
- E-commerce quarterly growth: 1.6 percent.
- E-commerce annual growth: 10.4 percent.
- Total retail quarterly growth: 1.1 percent.
- Total retail annual growth: 5.6 percent.

Not seasonally adjusted:

- Total retail sales: USD 1,950,126 million.
- E-commerce sales: USD 335,706 million.
- E-commerce share: 17.2 percent.
- E-commerce quarterly growth: 0.6 percent.
- E-commerce annual growth: 10.4 percent.

Q3 2026 estimates are preliminary and may be revised.

## 9. Statistical Uncertainty

Published 90 percent confidence intervals for
seasonally adjusted Q3 2026 growth:

| Metric | Estimate | Lower | Upper |
|---|---:|---:|---:|
| E-commerce QoQ | 1.6% | 1.2% | 2.0% |
| E-commerce YoY | 10.4% | 9.5% | 11.3% |
| Total retail QoQ | 1.1% | 0.9% | 1.3% |
| Total retail YoY | 5.6% | 5.1% | 6.1% |

Published sampling uncertainty measures:

- E-commerce sales coefficient of variation: 1.8%.
- E-commerce share standard error: 0.2 percentage points.
- E-commerce QoQ standard error: 0.2 percentage points.
- E-commerce YoY standard error: 0.5 percentage points.

Table 2 uncertainty measures are based on unadjusted
data and support confidence statements about both
adjusted and unadjusted estimates.

Sampling uncertainty does not capture all
nonsampling errors.

Potential nonsampling errors include nonresponse,
insufficient coverage, recording errors, coding errors,
and processing errors.

## 10. Supplemental Reporting and Confidentiality

The supplemental methodology describes publication
suppression when:

- At least 50 percent of an estimate is imputed.
- The coefficient of variation is at least 30 percent.
- The estimate fails disclosure review.

Complementary suppression protects confidential
values from reconstruction.

Suppressed and unpublished values must not be
interpreted as zero or reconstructed.

These rules are documented in the supplemental
methodology and should not be generalized without
verification to unrelated statistical products.

Supplemental industry tables were not included
in the selected analytical dataset.

## 11. Data Validation

Completed checks:

- Six source file checksums verified.
- Four Excel workbooks successfully parsed.
- Duplicate period-adjustment combinations checked.
- Adjusted and unadjusted reporting periods reconciled.
- Reported e-commerce shares validated against sales.
- Latest adjusted estimates reconciled against Table 1.
- Historical and quarterly analytical CSVs generated.

These checks establish source integrity and internal
consistency, not independent accuracy of the
underlying survey estimates.

## 12. AI Bias Detection and Mitigation

| Risk | Mitigation |
|---|---|
| Population coverage bias | Explicitly identify excluded businesses |
| Geographic overgeneralization | Limit conclusions to the United States |
| Seasonal interpretation bias | Distinguish adjustment methodologies |
| Inflation misinterpretation | Identify monetary estimates as nominal |
| False precision | Report preliminary status and uncertainty |
| Industry classification bias | Preserve source industry definitions |
| Confidentiality risk | Never reconstruct suppressed values |
| Demographic assumptions | Avoid unsupported demographic conclusions |
| Source inconsistency | Prioritize relevant release-specific evidence |
| Historical revision bias | Preserve snapshot dates and checksums |

These risks will inform prompt design, training
examples, held-out evaluation, and fairness testing.

## 13. Analytical Outputs

- data/processed/census_ecommerce_quarterly.csv
- data/processed/census_release_table1.csv
- data/processed/census_sampling_uncertainty.csv
- results/evaluation/census_preparation_summary.json

## 14. Reproduction

Run:

    uv sync
    uv run python -m rumana_syed_sba_928.prepare_census

The original source files must be available under
data/raw/census and match the checksum manifest.

## 15. Attribution

Source data: United States Census Bureau.

Derived calculations, AI prompts, analytical
interpretations, and recommendations are part of
the NovaInsights academic research project and
are not official Census Bureau conclusions.
