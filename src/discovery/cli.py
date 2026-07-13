"""CLI entry point for cloudability-discovery.

Usage:
    cldy-discovery "Company Name"

This CLI is designed to be called by an AI agent that has already gathered
research data. The agent should:
1. Use web_search to run queries from discovery.queries
2. Parse results into the data models from discovery.models
3. Call discovery.scorer.compute_icp_score() for scoring
4. Call discovery.estimator.estimate_cloud_spend() for spend estimation
5. Call discovery.html_generator.render_discovery_html() to produce the dashboard

For fully autonomous operation by an AI agent, see README.md.
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime

from .models import (
    CloudSpendEstimate,
    CompanyProfile,
    CompetitorDetection,
    DiscoveryBrief,
    Executive,
    FinOpsSignal,
    Hypothesis,
    ICPScore,
    TechSignal,
)
from .html_generator import render_discovery_html


def main():
    """CLI entry point.

    Accepts a JSON file with pre-gathered research data and generates
    the HTML dashboard. The JSON structure must match DiscoveryBrief fields.
    """
    parser = argparse.ArgumentParser(
        description="Generate a Cloudability sales discovery brief.",
        epilog="See README.md for AI agent usage instructions.",
    )
    parser.add_argument(
        "input",
        help="Path to JSON file containing research data (see README for schema)",
    )
    parser.add_argument(
        "-o", "--output",
        help="Output HTML path (default: ~/discovery-{company}.html)",
        default=None,
    )
    parser.add_argument(
        "--open",
        action="store_true",
        help="Open the generated HTML in the default browser",
    )

    args = parser.parse_args()

    # Load input data
    with open(args.input, "r") as f:
        data = json.load(f)

    # Build the DiscoveryBrief from JSON
    brief = build_brief_from_json(data)

    # Generate HTML
    output_path = render_discovery_html(brief, args.output)
    print(f"✅ Discovery brief generated: {output_path}")

    # Optionally open in browser
    if args.open:
        if sys.platform == "darwin":
            subprocess.run(["open", output_path])
        elif sys.platform == "linux":
            subprocess.run(["xdg-open", output_path])
        else:
            subprocess.run(["start", output_path], shell=True)


def build_brief_from_json(data: dict) -> DiscoveryBrief:
    """Construct a DiscoveryBrief from a JSON dictionary.

    The JSON schema mirrors the DiscoveryBrief dataclass structure.
    See README.md for the complete schema specification.
    """
    company = CompanyProfile(**data.get("company", {"name": "Unknown"}))

    icp_data = data.get("icp_score", {})
    icp_score = ICPScore(
        total=icp_data.get("total", 0),
        breakdown=icp_data.get("breakdown", {}),
        interpretation=icp_data.get("interpretation", ""),
        color=icp_data.get("color", "red"),
    )

    spend_data = data.get("cloud_spend", {})
    cloud_spend = CloudSpendEstimate(
        low_estimate=spend_data.get("low_estimate", 0),
        high_estimate=spend_data.get("high_estimate", 0),
        methodology=spend_data.get("methodology", "unknown"),
        confidence=spend_data.get("confidence", "low"),
        evidence=spend_data.get("evidence", []),
        providers_confirmed=spend_data.get("providers_confirmed", []),
        providers_likely=spend_data.get("providers_likely", []),
        commitment_signals=spend_data.get("commitment_signals", []),
    )

    hyp_data = data.get("hypothesis", {})
    hypothesis = Hypothesis(
        statement=hyp_data.get("statement", ""),
        trigger=hyp_data.get("trigger", ""),
        evidence=hyp_data.get("evidence", []),
    )

    tech_signals = [TechSignal(**t) for t in data.get("tech_signals", [])]
    finops_signals = [FinOpsSignal(**f) for f in data.get("finops_signals", [])]
    competitors = [CompetitorDetection(**c) for c in data.get("competitors", [])]
    executives = [Executive(**e) for e in data.get("executives", [])]

    return DiscoveryBrief(
        company=company,
        icp_score=icp_score,
        cloud_spend=cloud_spend,
        hypothesis=hypothesis,
        finops_maturity=data.get("finops_maturity", "Unknown"),
        tech_signals=tech_signals,
        finops_signals=finops_signals,
        competitors=competitors,
        executives=executives,
        recent_news=data.get("recent_news", []),
        discovery_questions=data.get("discovery_questions", []),
        value_props=data.get("value_props", []),
        objections=data.get("objections", []),
        recommended_next_step=data.get("recommended_next_step", ""),
        generated_at=datetime.now().strftime("%B %d, %Y at %I:%M %p"),
    )


if __name__ == "__main__":
    main()
