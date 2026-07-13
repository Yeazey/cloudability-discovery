"""Competitive intelligence - displacement angles and objection handling.

Provides structured competitive positioning data for IBM Cloudability
against known FinOps tools and approaches.
"""

COMPETITOR_PROFILES = {
    "CloudHealth": {
        "vendor": "Broadcom (acquired VMware)",
        "weakness": "Broadcom acquisition uncertainty, price increases, reduced R&D investment",
        "advantage": "Stability, continued investment, IBM backing, no acquisition risk",
        "displacement_trigger": "Broadcom contract renewal, price increase, support degradation",
    },
    "Native tools": {
        "vendor": "AWS Cost Explorer / Azure Cost Management / GCP Billing",
        "weakness": "Single cloud only, no optimization recs, no chargeback, no container allocation",
        "advantage": "Multi-cloud unified view, rightsizing, showback, containers, commitments",
        "displacement_trigger": "Multi-cloud adoption, K8s growth, org needing team accountability",
    },
    "Kubecost": {
        "vendor": "IBM (standalone)",
        "weakness": "K8s only, no full-stack optimization, no commitment management",
        "advantage": "Full platform: cloud + containers + AI + commitments. IBM owns both!",
        "displacement_trigger": "Need for full-stack visibility beyond just containers",
    },
    "Flexera": {
        "vendor": "Flexera (acquired ProsperOps, Chaos Genius in 2026)",
        "weakness": "Legacy ITAM focus, complex UI, weaker on cloud-native, bolted-on acquisitions",
        "advantage": "Born-in-cloud, modern UX, stronger automation, unified from day one",
        "displacement_trigger": "Cloud-native transformation, need for modern developer UX",
    },
    "CloudZero": {
        "vendor": "CloudZero",
        "weakness": "Engineering-focused, weaker finance features, smaller company, limited scale",
        "advantage": "Enterprise-grade, finance + engineering bridge, IBM scale and support",
        "displacement_trigger": "Enterprise requirements, CFO involvement, multi-cloud expansion",
    },
    "In-house / custom": {
        "vendor": "Internal engineering team",
        "weakness": "Maintenance burden, coverage gaps, key-person risk, opportunity cost",
        "advantage": "Maintained platform, 150+ integrations, community, no FTE cost",
        "displacement_trigger": "Key person leaves, tool falls behind, team wants to refocus on product",
    },
    "Vantage": {
        "vendor": "Vantage",
        "weakness": "Smaller company, less enterprise support, limited container story",
        "advantage": "Enterprise scale, IBM backing, Kubecost integration, deeper optimization",
        "displacement_trigger": "Need for enterprise support, container allocation, commitment mgmt",
    },
}

# Standard objection responses
OBJECTION_RESPONSES = {
    "We already have native tools": (
        "Native tools are great for single-cloud visibility. But they stop at your cloud boundary. "
        "When you have 2+ clouds, containers, or need team-level allocation, native tools create "
        "silos rather than answers. How much time does your team spend stitching reports together?"
    ),
    "We built something in-house": (
        "Many sophisticated teams do. The question is: how many FTEs maintain it, and what else "
        "could they build? We typically see 2-4 engineers maintaining custom cost tooling — that's "
        "$500K-$1M/year in opportunity cost. Plus, does it cover rightsizing, commitments, "
        "anomaly detection, and container allocation?"
    ),
    "We're already managing costs well": (
        "Great — that means you value cost discipline. Even mature teams find 15-25% optimization "
        "opportunities because the landscape changes constantly: new instance types, commitment "
        "options, pricing changes. On $X spend, even 5% savings is $Y. What would you do with that?"
    ),
    "We're locked in with a competitor": (
        "Understood. When does that contract come up for renewal? Many customers run evaluations "
        "6 months before renewal. We can show you a comparison of what you'd get with Cloudability "
        "— no pressure, just data for your decision."
    ),
    "It's not a priority right now": (
        "Completely fair. What typically makes it a priority is either a surprise bill, a board "
        "question about cloud ROI, or a CFO mandate for cost accountability. If any of those "
        "happen, we'd love to be the first call. Can I share a quick benchmark of how companies "
        "your size typically manage this?"
    ),
}
