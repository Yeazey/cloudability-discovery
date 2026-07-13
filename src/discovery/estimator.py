"""Cloud spend estimation engine.

Estimates annual cloud spend using multiple methodologies:
1. Direct disclosure (best) - from SEC filings or earnings calls
2. Revenue-based estimation - Revenue × IT% × Cloud%
3. Employee-based estimation - employees × per-capita spend
"""

from .models import CloudSpendEstimate


# Industry benchmarks for revenue-based estimation
INDUSTRY_BENCHMARKS = {
    "technology_saas": {"it_pct": 0.12, "cloud_pct": 0.70},
    "financial_services": {"it_pct": 0.085, "cloud_pct": 0.40},
    "healthcare": {"it_pct": 0.05, "cloud_pct": 0.325},
    "retail_ecommerce": {"it_pct": 0.04, "cloud_pct": 0.50},
    "manufacturing": {"it_pct": 0.025, "cloud_pct": 0.275},
    "media_entertainment": {"it_pct": 0.065, "cloud_pct": 0.60},
    "government": {"it_pct": 0.04, "cloud_pct": 0.25},
    "telecom": {"it_pct": 0.06, "cloud_pct": 0.35},
    "energy": {"it_pct": 0.03, "cloud_pct": 0.25},
    "education": {"it_pct": 0.05, "cloud_pct": 0.30},
}

# Per-employee cloud spend estimates
EMPLOYEE_SPEND = {
    "tech": {"low": 15_000, "high": 25_000},
    "non_tech": {"low": 3_000, "high": 8_000},
}


def estimate_cloud_spend(
    revenue_billions: float | None = None,
    employees: int | None = None,
    industry: str = "technology_saas",
    is_tech_company: bool = True,
    direct_evidence: float | None = None,
    direct_evidence_description: str = "",
) -> CloudSpendEstimate:
    """Estimate annual cloud spend using available data.

    Uses the best available methodology:
    - If direct_evidence is provided (e.g., from SEC filing), use it
    - Otherwise, uses revenue-based and employee-based estimates

    Args:
        revenue_billions: Annual revenue in billions USD.
        employees: Total employee count.
        industry: Industry key from INDUSTRY_BENCHMARKS.
        is_tech_company: Whether the company is primarily a tech company.
        direct_evidence: Direct cloud spend figure in millions (if found in filings).
        direct_evidence_description: Source of the direct evidence.

    Returns:
        CloudSpendEstimate with low/high range and methodology.

    Example:
        >>> est = estimate_cloud_spend(revenue_billions=4.68, industry="technology_saas")
        >>> est.low_estimate > 0
        True
    """
    evidence = []

    # Method 1: Direct disclosure
    if direct_evidence is not None:
        low = direct_evidence * 0.9
        high = direct_evidence * 1.2
        methodology = "direct_disclosure"
        confidence = "high"
        evidence.append(f"Direct: {direct_evidence_description}")
        return CloudSpendEstimate(
            low_estimate=low,
            high_estimate=high,
            methodology=methodology,
            confidence=confidence,
            evidence=evidence,
        )

    estimates = []

    # Method 2: Revenue-based
    if revenue_billions is not None:
        benchmarks = INDUSTRY_BENCHMARKS.get(
            industry, INDUSTRY_BENCHMARKS["technology_saas"]
        )
        it_spend = revenue_billions * 1000 * benchmarks["it_pct"]  # in millions
        cloud_spend = it_spend * benchmarks["cloud_pct"]
        estimates.append(cloud_spend)
        evidence.append(
            f"Revenue-based: ${revenue_billions:.1f}B × "
            f"{benchmarks['it_pct']*100:.0f}% IT × "
            f"{benchmarks['cloud_pct']*100:.0f}% cloud = ${cloud_spend:.0f}M"
        )

    # Method 3: Employee-based
    if employees is not None:
        spend_range = EMPLOYEE_SPEND["tech" if is_tech_company else "non_tech"]
        emp_low = employees * spend_range["low"] / 1_000_000  # in millions
        emp_high = employees * spend_range["high"] / 1_000_000
        estimates.append((emp_low + emp_high) / 2)
        evidence.append(
            f"Employee-based: {employees:,} × ${spend_range['low']:,}-"
            f"${spend_range['high']:,}/employee = ${emp_low:.0f}M-${emp_high:.0f}M"
        )

    if not estimates:
        return CloudSpendEstimate(
            low_estimate=0,
            high_estimate=0,
            methodology="none",
            confidence="low",
            evidence=["Insufficient data for estimation"],
        )

    # Combine estimates
    avg = sum(estimates) / len(estimates)
    low = avg * 0.7
    high = avg * 1.3
    methodology = "revenue_based" if revenue_billions else "employee_based"
    confidence = "medium" if len(estimates) > 1 else "low"

    return CloudSpendEstimate(
        low_estimate=round(low, 1),
        high_estimate=round(high, 1),
        methodology=methodology,
        confidence=confidence,
        evidence=evidence,
    )
