"""ICP scoring engine for Cloudability discovery.

Computes a 0-100 score based on detected signals from research.
"""

from .models import ICPScore


# Signal definitions with max points
SCORING_SIGNALS = {
    "cloud_spend_over_5m": {
        "points": 20,
        "description": "Estimated cloud spend >$5M/year",
    },
    "multi_cloud": {
        "points": 15,
        "description": "Multi-cloud confirmed (2+ providers named)",
    },
    "finops_hiring": {
        "points": 15,
        "description": "FinOps/cloud cost roles hiring NOW",
    },
    "kubernetes_at_scale": {
        "points": 10,
        "description": "Kubernetes / containers at scale",
    },
    "recent_migration": {
        "points": 10,
        "description": "Recent cloud migration (last 12 months)",
    },
    "no_finops_tool": {
        "points": 10,
        "description": "No FinOps tool detected OR native tools only",
    },
    "cost_mandate": {
        "points": 10,
        "description": "Cost reduction mandate (CEO/CFO quote)",
    },
    "large_org": {
        "points": 5,
        "description": "Large org (>2000 employees)",
    },
    "competitor_displacement": {
        "points": 5,
        "description": "Using a competitor tool (displacement opportunity)",
    },
}


def compute_icp_score(signals_detected: dict[str, bool]) -> ICPScore:
    """Compute ICP score from detected signals.

    Args:
        signals_detected: Dictionary mapping signal names (from SCORING_SIGNALS keys)
                         to True/False for whether the signal was found.

    Returns:
        ICPScore with total, breakdown, interpretation, and color.

    Example:
        >>> signals = {
        ...     "cloud_spend_over_5m": True,
        ...     "multi_cloud": True,
        ...     "finops_hiring": False,
        ...     "kubernetes_at_scale": True,
        ...     "recent_migration": False,
        ...     "no_finops_tool": True,
        ...     "cost_mandate": True,
        ...     "large_org": True,
        ...     "competitor_displacement": False,
        ... }
        >>> score = compute_icp_score(signals)
        >>> score.total
        70
    """
    breakdown = {}
    total = 0

    for signal_name, detected in signals_detected.items():
        if detected and signal_name in SCORING_SIGNALS:
            points = SCORING_SIGNALS[signal_name]["points"]
            breakdown[SCORING_SIGNALS[signal_name]["description"]] = points
            total += points

    # Determine interpretation and color
    if total >= 80:
        interpretation = "🟢 Strong ICP fit — high priority pursuit"
        color = "green"
    elif total >= 60:
        interpretation = "🟡 Good fit — worth exploring"
        color = "yellow"
    elif total >= 40:
        interpretation = "🟠 Moderate fit — qualify further"
        color = "orange"
    else:
        interpretation = "🔴 Weak fit — likely not ready"
        color = "red"

    return ICPScore(
        total=total,
        breakdown=breakdown,
        interpretation=interpretation,
        color=color,
    )
