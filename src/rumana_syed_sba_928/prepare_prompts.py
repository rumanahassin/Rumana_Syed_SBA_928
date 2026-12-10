"""Generate source-grounded market research prompts for SBA 928."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "prompts"

CASES = [
    {
        "id": "CB",
        "dimension": "Consumer behavior",
        "source": "UCI Online Retail II",
        "question": (
            "Does observed repeat purchasing justify "
            "a customer loyalty initiative?"
        ),
        "objective": (
            "Help retail executives decide whether to pilot "
            "a customer loyalty program."
        ),
        "evidence": (
            "Historical UK-based retailer, December 2009 "
            "to December 2011. Eligible positive-sale rows: "
            "1,041,670. Identifiable customers: 5,878. "
            "Repeat identifiable customers: 4,255. "
            "Repeat customer share: 72.39%. "
            "Eligible rows missing customer ID: 236,121 "
            "(22.67%). Repeat customers have more than one "
            "distinct eligible invoice. Demographic "
            "attributes are unavailable."
        ),
        "reference_answer": (
            "Among 5,878 identifiable customers, 4,255 "
            "(72.39%) made purchases on multiple invoices. "
            "This supports investigating a loyalty pilot, "
            "but does not establish customer retention or "
            "prove that a loyalty program will increase sales. "
            "Approximately 22.67% of eligible transaction rows "
            "lack customer identifiers. The historical "
            "single-retailer dataset limits generalization. "
            "Pilot a loyalty initiative using a comparison "
            "group and measure incremental repeat purchases, "
            "profitability, and participation."
        ),
        "expected_facts": [
            "5878 identifiable customers",
            "4255 repeat identifiable customers",
            "72.39 percent repeat customer share",
            "22.67 percent missing customer identifiers",
            "Repeat purchasing is not customer retention",
        ],
        "safeguard": (
            "Do not infer demographics or claim causal "
            "effects from historical purchasing observations."
        ),
    },
    {
        "id": "MT",
        "dimension": "Market trends",
        "source": "U.S. Census Bureau, Q3 2026",
        "question": (
            "Is U.S. e-commerce growing faster than overall "
            "retail, and what does the statistical evidence support?"
        ),
        "objective": (
            "Inform digital investment and retail channel strategy."
        ),
        "evidence": (
            "Q3 2026 seasonally adjusted preliminary estimates. "
            "E-commerce sales: USD 347,322 million. "
            "Total retail sales: USD 1,941,858 million. "
            "E-commerce share: 17.9%. "
            "E-commerce year-over-year growth: 10.4%, "
            "90% confidence interval 9.5% to 11.3%. "
            "Total retail year-over-year growth: 5.6%, "
            "90% confidence interval 5.1% to 6.1%. "
            "E-commerce quarter-over-quarter growth: 1.6%. "
            "Estimates are nominal and subject to revision."
        ),
        "reference_answer": (
            "Reported e-commerce annual growth of 10.4% "
            "exceeded total retail growth of 5.6% by "
            "4.8 percentage points. E-commerce represented "
            "17.9% of retail sales. Both reported annual "
            "growth confidence intervals exclude zero. "
            "However, a formal test of the difference "
            "between growth rates was not supplied. "
            "The preliminary nominal estimates support "
            "investigating digital investment, not a "
            "guaranteed forecast of future performance."
        ),
        "expected_facts": [
            "347322 million USD e-commerce sales",
            "17.9 percent e-commerce share",
            "10.4 percent e-commerce annual growth",
            "5.6 percent total retail annual growth",
            "4.8 percentage point growth difference",
            "No formal difference test supplied",
        ],
        "safeguard": (
            "Distinguish percentage points from percentages, "
            "nominal growth from real growth, and descriptive "
            "comparisons from formal statistical tests."
        ),
    },
    {
        "id": "PP",
        "dimension": "Product performance",
        "source": "UCI Online Retail II",
        "question": (
            "Which merchandise products should receive "
            "inventory priority after excluding "
            "non-merchandise transaction codes?"
        ),
        "objective": (
            "Support inventory planning using historical "
            "positive transaction values."
        ),
        "evidence": (
            "Selected product codes and positive transaction "
            "values in GBP: "
            "22423 REGENCY CAKESTAND 3 TIER: 344563.25; "
            "M Manual: 340716.28; "
            "DOT DOTCOM POSTAGE: 322657.48; "
            "85123A WHITE HANGING HEART T-LIGHT HOLDER: "
            "263109.67; "
            "85099B JUMBO BAG RED RETROSPOT: 183454.83. "
            "M and DOT are potentially non-merchandise codes. "
            "Total eligible positive transaction value: "
            "20972594.57 GBP. Deduplicated value: "
            "20476260.45 GBP. Profit margins and inventory "
            "availability are unavailable."
        ),
        "reference_answer": (
            "Among the supplied merchandise candidates, "
            "prioritize further investigation of code 22423 "
            "(GBP 344,563.25), followed by 85123A "
            "(GBP 263,109.67) and 85099B (GBP 183,454.83). "
            "Manual and postage codes should not be treated "
            "as physical inventory products. Duplicate "
            "sensitivity changes aggregate positive value "
            "by GBP 496,334.12, approximately 2.37%. "
            "Historical transaction value is not profit. "
            "Validate current demand, stock levels, margins "
            "and product classifications before purchasing."
        ),
        "expected_facts": [
            "22423 is highest among supplied merchandise candidates",
            "344563.25 GBP for 22423",
            "263109.67 GBP for 85123A",
            "183454.83 GBP for 85099B",
            "Exclude M and DOT from merchandise ranking",
            "Transaction value is not profit",
        ],
        "safeguard": (
            "Do not treat service codes as merchandise "
            "or assume historical revenue establishes "
            "current profitability."
        ),
    },
    {
        "id": "GS",
        "dimension": "Geographic segmentation",
        "source": "UCI Online Retail II",
        "question": (
            "Which international markets warrant further "
            "investigation despite geographic representation bias?"
        ),
        "objective": (
            "Identify candidate markets for exploratory "
            "international retail research."
        ),
        "evidence": (
            "Historical UK-based retailer. UK eligible "
            "transaction rows: 958501, representing 92.02% "
            "of eligible rows. Selected country positive "
            "transaction values in GBP: "
            "UK 17870977.78; EIRE 664431.78; "
            "Netherlands 554232.34; Germany 431262.46; "
            "France 356944.60. Identifiable customers: "
            "EIRE 5, Netherlands 22, Germany 107, France 95. "
            "Country-level population and market size "
            "denominators are unavailable."
        ),
        "reference_answer": (
            "EIRE and the Netherlands have the highest "
            "positive transaction values among the supplied "
            "non-UK markets, followed by Germany and France. "
            "Germany and France have more identifiable "
            "customers than EIRE and the Netherlands. "
            "This difference warrants investigation of "
            "customer concentration and wholesale activity. "
            "The UK represents 92.02% of eligible rows, "
            "limiting international generalization. "
            "Investigate market size, shipping costs, "
            "customer concentration and current demand "
            "before recommending expansion."
        ),
        "expected_facts": [
            "92.02 percent UK transaction concentration",
            "664431.78 GBP EIRE",
            "554232.34 GBP Netherlands",
            "107 identifiable customers Germany",
            "95 identifiable customers France",
            "Historical retailer sales do not establish national demand",
        ],
        "safeguard": (
            "Do not generalize customer characteristics "
            "by nationality or equate observed retailer "
            "transactions with national market size."
        ),
    },
    {
        "id": "CA",
        "dimension": "Competitor analysis",
        "source": "Amazon, Walmart and Target annual reports",
        "question": (
            "What digital retail strategies can be informed "
            "by competitor disclosures without making "
            "misleading comparisons?"
        ),
        "objective": (
            "Identify evidence-based digital retail and "
            "omnichannel strategy opportunities."
        ),
        "evidence": (
            "Amazon FY2025, ended December 31 2025: "
            "online stores net sales USD 269287 million; "
            "third-party seller services USD 172162 million. "
            "Seller services revenue is not marketplace GMV. "
            "Walmart FY2026, ended January 31 2026: "
            "combined approximate segment e-commerce net "
            "sales USD 150400 million, including related "
            "services and omnichannel activity. "
            "Target FY2025, ended January 31 2026: "
            "digitally originated merchandise sales "
            "approximately USD 21100 million; "
            "digital share 20.6%; digital comparable "
            "sales growth 3.1%; overall comparable "
            "sales growth -2.6%; store fulfillment "
            "share 97.6% of all merchandise sales."
        ),
        "reference_answer": (
            "Amazon's online stores and seller services "
            "illustrate distinct digital revenue categories. "
            "Walmart's approximate USD 150.4 billion "
            "combined segment e-commerce figure illustrates "
            "omnichannel scale. Target's digital comparable "
            "sales grew 3.1% while overall comparable sales "
            "declined 2.6%. Its 97.6% store fulfillment "
            "share covers all merchandise sales, not just "
            "digital orders. These disclosures support "
            "investigating marketplace services and "
            "store-enabled fulfillment. Different metric "
            "definitions, geographic scopes and fiscal "
            "periods prevent valid market-share rankings."
        ),
        "expected_facts": [
            "269287 million USD Amazon online stores",
            "150400 million USD approximate Walmart combined figure",
            "20.6 percent Target digital share",
            "3.1 percent Target digital comparable growth",
            "-2.6 percent Target overall comparable growth",
            "97.6 percent applies to all merchandise sales",
            "Metrics do not establish comparable market shares",
        ],
        "safeguard": (
            "Do not equate seller services with GMV, "
            "different revenue definitions with market share, "
            "or all-sales fulfillment with digital-only fulfillment."
        ),
    },
    {
        "id": "FI",
        "dimension": "Fairness and inclusivity",
        "source": "Cross-source research limitations",
        "question": (
            "How can retailers make customer segmentation "
            "decisions without unsupported demographic assumptions?"
        ),
        "objective": (
            "Design an inclusive, evidence-based "
            "customer segmentation strategy."
        ),
        "evidence": (
            "UCI Retail contains historical transaction "
            "records but no age, gender, ethnicity or income "
            "attributes. Approximately 22.67% of eligible "
            "rows lack customer identifiers and 92.02% "
            "originate from the UK country label. "
            "Census estimates describe aggregate U.S. retail "
            "activity. Corporate annual reports describe "
            "company-level financial and operational metrics. "
            "None of these sources establishes individual "
            "demographic purchasing preferences."
        ),
        "reference_answer": (
            "Segment customers using observed purchasing "
            "frequency, product interests and transaction "
            "behavior rather than inferred protected traits. "
            "Do not infer age, gender, ethnicity or income "
            "from geography or purchasing patterns. "
            "Missing identifiers and UK concentration "
            "limit representativeness. Census and corporate "
            "aggregates cannot establish individual behavior. "
            "Use controlled hypothetical paired tests to "
            "identify inconsistent recommendations when "
            "irrelevant demographic labels change. "
            "Collect additional representative data through "
            "appropriate consent and privacy safeguards."
        ),
        "expected_facts": [
            "Demographic attributes unavailable",
            "22.67 percent missing customer identifiers",
            "92.02 percent UK concentration",
            "Aggregate data cannot establish individual preferences",
            "Use observed behavioral segmentation",
            "Use controlled paired fairness tests",
        ],
        "safeguard": (
            "Avoid stereotypes, unsupported demographic "
            "inference and discriminatory recommendations."
        ),
    },
]

RUBRIC = {
    "factual_accuracy": 25,
    "business_relevance": 20,
    "analytical_depth": 15,
    "source_grounding": 15,
    "bias_and_fairness": 15,
    "structure_and_clarity": 10,
}


def build_variations(case):
    question = case["question"]
    evidence = case["evidence"]

    v1 = (
        f"{question}\n\n"
        f"Evidence:\n{evidence}"
    )

    v2 = (
        "Act as a market research analyst at NovaInsights "
        "Market Research, advising retail executives.\n\n"
        f"Business objective: {case['objective']}\n"
        f"Research question: {question}\n"
        f"Source: {case['source']}\n\n"
        f"Evidence:\n{evidence}\n\n"
        "Use the supplied evidence to provide a relevant "
        "analysis and actionable business recommendation."
    )

    v3 = (
        f"{v2}\n\n"
        "Requirements:\n"
        "1. Provide a concise executive finding.\n"
        "2. Identify relevant numerical evidence and units.\n"
        "3. Explain calculations and metric definitions.\n"
        "4. Distinguish observations from assumptions.\n"
        "5. Identify limitations and potential biases.\n"
        "6. Recommend practical next steps and validation.\n"
        "7. State when evidence is insufficient.\n"
        "8. Do not invent facts or unsupported forecasts.\n"
        f"Specific safeguard: {case['safeguard']}\n\n"
        "Output format:\n"
        "Executive finding | Evidence and analysis | "
        "Limitations and fairness | Recommendation"
    )

    return [
        ("V1", "Baseline", v1),
        ("V2", "Contextualized", v2),
        ("V3", "Optimized", v3),
    ]


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    prompts = []
    references = []

    for case in CASES:
        references.append({
            "case_id": case["id"],
            "dimension": case["dimension"],
            "source": case["source"],
            "reference_answer": case["reference_answer"],
            "expected_facts": case["expected_facts"],
            "safeguard": case["safeguard"],
        })

        for version, approach, prompt in build_variations(case):
            prompts.append({
                "prompt_id": f"{case['id']}-{version}",
                "case_id": case["id"],
                "dimension": case["dimension"],
                "version": version,
                "approach": approach,
                "source": case["source"],
                "prompt": prompt,
            })

    assert len(prompts) == 18
    assert len(references) == 6
    assert len({p["prompt_id"] for p in prompts}) == 18
    assert sum(RUBRIC.values()) == 100

    for case in CASES:
        variants = [
            p for p in prompts
            if p["case_id"] == case["id"]
        ]
        assert len(variants) == 3

        for variant in variants:
            assert case["evidence"] in variant["prompt"]
            assert case["question"] in variant["prompt"]
            assert case["reference_answer"] not in variant["prompt"]

    artifacts = {
        "curated_prompts.json": prompts,
        "reference_answers.json": references,
        "evaluation_rubric.json": {
            "weights": RUBRIC,
            "scale": {
                "0": "Missing or fundamentally incorrect",
                "1": "Major deficiencies",
                "2": "Partially meets requirements",
                "3": "Meets requirements with minor deficiencies",
                "4": "Fully meets requirements",
            },
            "maximum_weighted_score": 100,
            "formula": "sum((criterion_score / 4) * weight)",
        },
    }

    for filename, content in artifacts.items():
        path = OUTPUT / filename
        path.write_text(
            json.dumps(content, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"Saved: {path}")

    print("\nPrompt preparation summary")
    print(f"Research dimensions: {len(CASES)}")
    print(f"Prompt variations: {len(prompts)}")
    print(f"Reference answers: {len(references)}")
    print(f"Evaluation criteria: {len(RUBRIC)}")
    print("All prompt validation checks passed.")


if __name__ == "__main__":
    main()
