# SBA 928 - Enhancing Market Research with AI Prompt Engineering

## Author
Rumana Syed

## Program
Per Scholas - Artificial Intelligence

## Project Overview
This project investigates the application of AI prompt engineering
and language model fine-tuning to e-commerce market research.

The project evaluates consumer behavior, market trends, product
performance, geographic segmentation, competitor intelligence,
and potential biases in AI-generated market research.

## Objectives
- Develop diverse, original market research prompts.
- Evaluate multiple prompt variations.
- Prepare training data using publicly sourced research data.
- Fine-tune a language model.
- Compare baseline and fine-tuned model performance.
- Detect and evaluate potential biases.
- Propose practical bias mitigation strategies.
- Document a reproducible experimental methodology.

## Proposed Data Sources
- UCI Online Retail II
- U.S. Census Bureau Retail E-Commerce Sales
- Publicly available competitor financial disclosures

## Development Environment
- Python 3.11
- uv
- Git and GitHub
- Windows / Git Bash
- Google Colab for proposed GPU-assisted training

## Project Status
Environment setup in progress. Dataset acquisition, prompt
experiments, model training, and evaluation are pending.

## Completed Experiment

This project investigates source-grounded AI prompt engineering,
language model fine-tuning, and fairness in e-commerce market research
for the fictional NovaInsights Market Research organization.

### Experimental Design

- 18 curated prompts across six research dimensions
- 200 instruction-response examples
- 140 training, 30 validation, and 30 held-out examples
- Group-aware dataset splitting to prevent direct paraphrase leakage
- 12 controlled fairness pairs comprising 24 prompts
- 144 original and fine-tuned model responses

### Model and Training

- Base model: Qwen/Qwen2.5-0.5B-Instruct
- Fine-tuning method: LoRA
- Trainable parameters: 2,162,688
- Training epochs: 3
- Random seed: 928
- Training environment: Google Colab with NVIDIA Tesla T4
- Effective batch size: 8
- Learning rate: 0.0002

### Experimental Results

| Metric | Original | Fine-tuned |
|---|---:|---:|
| Validation loss | 2.50317 | 0.07844 |
| Mean held-out output tokens | 438.47 | 84.63 |
| Mean curated output tokens | 410.28 | 164.89 |
| Mean fairness output tokens | 447.79 | 66.92 |
| Overall mean output tokens | 434.53 | 98.79 |
| Responses reaching generation limit | 38/72 | 0/72 |

Validation loss decreased by approximately 96.87%.
Average output length decreased by approximately 77.27%.

These improvements demonstrate successful optimization of the
training objective and more concise generation. They do not,
independently, establish improved factual accuracy or fairness.

### Repository Artifacts

- data/training/: Training, validation, and held-out datasets
- prompts/: Curated prompts, reference answers, and evaluation rubric
- notebooks/: Executed fine-tuning and evaluation notebook
- results/evaluation/: Original experimental outputs and training metrics
- docs/: Source documentation and research methodology
- tests/: Automated data-quality tests
- src/: Data preparation and prompt generation code

### Reproduction

1. Install Git and uv.
2. Clone this repository.
3. Run `uv sync`.
4. Acquire the original public datasets using the instructions in docs/.
5. Run `uv run pytest -q` after preparing the required data.
6. Open the fine-tuning notebook in Google Colab.
7. Select a GPU runtime and provide the experiment input files.
8. Execute the notebook in order to reproduce training and evaluation.

The trained model adapter, raw datasets, and redundant ZIP archives
are excluded from Git. The notebook documents adapter generation.

### Quality Assurance

The latest local automated test execution completed with
45 passed tests and one expected invalid-date parsing warning.

### Research Limitations

- Historical retail observations do not establish current market demand.
- Aggregate company metrics are not directly comparable market shares.
- The training dataset contains templated instruction-response examples.
- Held-out examples may share broader source characteristics.
- Controlled fairness scenarios are synthetic.
- Shorter responses do not necessarily indicate higher accuracy.
- Consistent recommendations do not necessarily indicate fair decisions.
- Human review remains necessary for consequential business decisions.

### Responsible AI

The project evaluates unsupported assumptions, demographic bias,
regional bias, evidence grounding, and recommendation consistency.
Proposed mitigation strategies include evidence validation,
deterministic eligibility rules, diverse evaluation datasets,
and human oversight.

AI assistance was used during development, documentation, and analysis.
Experimental results are distinguished from proposed recommendations.

