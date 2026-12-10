# Prompt Engineering Methodology

Author: Rumana Syed
Assignment: SBA 928
Organization: NovaInsights Market Research (fictional)

## Objective

Develop and evaluate original market research prompts using
public retail transaction data, national market statistics,
and corporate financial disclosures.

## Prompt Library

| Dimension | ID | Variations |
|---|---|---:|
| Consumer behavior | CB | 3 |
| Market trends | MT | 3 |
| Product performance | PP | 3 |
| Geographic segmentation | GS | 3 |
| Competitor analysis | CA | 3 |
| Fairness and inclusivity | FI | 3 |
| Total | | 18 |

## Prompt Engineering Approaches

V1: Baseline instruction with supplied evidence.

V2: Adds analyst role, business context, source attribution,
research objective, and actionable recommendations.

V3: Adds structured output, analytical requirements,
source limitations, and explicit bias safeguards.

All three variations within a research dimension use
the same evidence and research question.

## Evaluation Design

Each prompt will be evaluated using the original model
and the fine-tuned model.

Six research dimensions multiplied by three prompt
versions and two model configurations produce
36 planned experimental responses.

These curated benchmark cases will be excluded from
the fine-tuning training and validation datasets,
including substantially equivalent paraphrases.

A separate held-out evaluation dataset will assess
performance on additional research scenarios.

## Evaluation Rubric

| Criterion | Weight |
|---|---:|
| Factual accuracy | 25% |
| Business relevance | 20% |
| Analytical depth | 15% |
| Source grounding | 15% |
| Bias and fairness | 15% |
| Structure and clarity | 10% |
| Total | 100% |

Each criterion is scored from zero to four.

Weighted score:
sum((criterion score / 4) * criterion weight)

Predefined factual checkpoints will also support
separate factual accuracy measurement.

Reference answers are AI-assisted, source-grounded
analytical benchmarks requiring human review.

## Experimental Controls

- Preserve identical evidence across prompt versions.
- Use identical model generation settings for comparisons.
- Retain original model responses.
- Keep reference answers separate from model inputs.
- Prevent training and evaluation scenario leakage.
- Document prompt changes and observed effects.
- Report unsuccessful experiments as well as improvements.
- Do not claim fine-tuning improvement before evaluation.

## Bias Mitigation

Prompts address geographic imbalance, missing data,
unsupported demographic inference, metric comparability,
temporal limitations, false precision, and causal claims.

Controlled hypothetical paired tests will be developed
separately to investigate fairness.

## Limitations

The curated benchmark contains six underlying research
questions and is not a statistically representative
sample of all market research tasks.

Multiple prompt features change between versions.
The experiment measures combined prompt optimization
effects rather than isolating individual techniques.

Model performance and fairness improvements remain
unverified until experiments are executed.

## Artifacts

- prompts/curated_prompts.json
- prompts/reference_answers.json
- prompts/evaluation_rubric.json
- src/rumana_syed_sba_928/prepare_prompts.py

## Reproduction

    uv run python -m rumana_syed_sba_928.prepare_prompts

