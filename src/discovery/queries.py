"""Search query templates for company research.

This module defines the 12 parallel research queries organized in 4 batches.
An AI agent executing this skill should run these searches using its web_search
capability, substituting {company} with the target company name.
"""


def get_research_queries(company: str) -> dict[str, list[str]]:
    """Return all research queries organized by batch.

    Args:
        company: The company name to research.

    Returns:
        Dictionary with batch names as keys and lists of search queries as values.
    """
    return {
        "batch_1_basics": [
            f'"{company}" revenue employees industry cloud',
            f'"{company}" "AWS" OR "Azure" OR "GCP" OR "cloud" annual report OR 10-K',
            f'"{company}" earnings call cloud OR AI OR infrastructure 2025 OR 2026',
        ],
        "batch_2_finops": [
            f'"{company}" FinOps OR "cloud cost" OR "cloud financial management" job',
            f'"{company}" Snowflake OR Databricks OR Kubernetes OR Terraform OR "multi-cloud"',
            f'"{company}" "CloudHealth" OR "Cloudability" OR "Kubecost" OR "Flexera" OR "Spot.io"',
        ],
        "batch_3_strategy": [
            f'"{company}" cloud migration OR digital transformation 2025 OR 2026',
            f'"{company}" CTO OR CIO OR "VP Engineering" OR "VP Infrastructure" cloud',
            f'"{company}" "cost reduction" OR "operational efficiency" OR "margin improvement"',
        ],
        "batch_4_ecosystem": [
            f'"{company}" Deloitte OR Accenture OR Capgemini consulting cloud',
            f'"{company}" site:sec.gov OR "SEC filing" "cloud computing" OR "hosting"',
            f'"{company}" G2 OR Gartner "cloud cost" OR "FinOps" OR "cloud management"',
        ],
    }


# Keywords that indicate FinOps buying intent in job postings
FINOPS_HIGH_INTENT_KEYWORDS = [
    "cloud cost optimization",
    "FinOps",
    "cost allocation framework",
    "showback",
    "chargeback",
    "reserved instance strategy",
    "savings plans management",
    "cloud financial management",
    "cost visibility",
    "rightsizing recommendations",
    "cloud waste",
    "anomaly detection",
    "cost governance",
    "tagging strategy",
]

FINOPS_MEDIUM_INTENT_KEYWORDS = [
    "reduce cloud spend",
    "cloud budget accountability",
    "engineering cost ownership",
    "infrastructure cost forecasting",
    "multi-cloud cost normalization",
    "spend predictability",
    "cost-per-customer",
    "cloud economics",
    "commitment discount management",
]

COMPETITOR_TOOL_KEYWORDS = [
    "Cloudability",
    "CloudHealth",
    "Spot.io",
    "Flexera",
    "Kubecost",
    "CloudZero",
    "Finout",
    "nOps",
    "ProsperOps",
    "Vantage",
    "Cast AI",
    "Zesty",
    "AWS Cost Explorer",
    "Azure Cost Management",
    "GCP Billing",
]
