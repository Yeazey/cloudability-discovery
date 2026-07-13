"""Data models for discovery research results."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class CompanyProfile:
    """Core company information."""
    name: str
    ticker: Optional[str] = None
    website: Optional[str] = None
    industry: str = "Unknown"
    revenue: Optional[str] = None
    revenue_numeric: Optional[float] = None  # in billions
    employees: Optional[int] = None
    hq_location: str = "Unknown"
    founded: Optional[str] = None
    ownership: str = "Unknown"  # public, private, PE-backed
    description: str = ""
    market_cap: Optional[str] = None


@dataclass
class CloudSpendEstimate:
    """Cloud spend estimation with methodology."""
    low_estimate: float  # annual, in millions
    high_estimate: float
    methodology: str  # "direct_disclosure", "revenue_based", "employee_based"
    confidence: str  # "high", "medium", "low"
    evidence: list[str] = field(default_factory=list)
    providers_confirmed: list[str] = field(default_factory=list)  # ["AWS", "Azure", "GCP"]
    providers_likely: list[str] = field(default_factory=list)
    commitment_signals: list[str] = field(default_factory=list)


@dataclass
class TechSignal:
    """A detected technology signal."""
    category: str  # "cloud_provider", "container", "iac", "ai_ml", "observability", "data"
    name: str
    status: str  # "confirmed", "likely", "unknown"
    source: str  # citation


@dataclass
class FinOpsSignal:
    """A FinOps buying signal."""
    signal_type: str  # "job_posting", "org_change", "cost_mandate", "tool_mention"
    description: str
    strength: str  # "high", "medium", "low"
    source: str
    url: Optional[str] = None


@dataclass
class CompetitorDetection:
    """Detected competitive tool usage."""
    tool_name: str
    detection_source: str  # "job_posting", "case_study", "review", "press_release"
    displacement_angle: str
    url: Optional[str] = None


@dataclass
class Executive:
    """Key executive."""
    title: str
    name: str
    relevance: str  # why they matter for this deal


@dataclass
class ICPScore:
    """ICP scoring breakdown."""
    total: int  # 0-100
    breakdown: dict[str, int] = field(default_factory=dict)  # signal -> points
    interpretation: str = ""  # "Strong ICP fit", etc.
    color: str = "green"  # green, yellow, orange, red


@dataclass
class Hypothesis:
    """The testable sales hypothesis."""
    statement: str
    trigger: str
    evidence: list[str] = field(default_factory=list)


@dataclass
class DiscoveryBrief:
    """Complete discovery research output."""
    company: CompanyProfile
    icp_score: ICPScore
    cloud_spend: CloudSpendEstimate
    hypothesis: Hypothesis
    finops_maturity: str  # "Crawl", "Walk", "Run"
    tech_signals: list[TechSignal] = field(default_factory=list)
    finops_signals: list[FinOpsSignal] = field(default_factory=list)
    competitors: list[CompetitorDetection] = field(default_factory=list)
    executives: list[Executive] = field(default_factory=list)
    recent_news: list[str] = field(default_factory=list)
    discovery_questions: list[str] = field(default_factory=list)
    value_props: list[dict[str, str]] = field(default_factory=list)
    objections: list[dict[str, str]] = field(default_factory=list)
    recommended_next_step: str = ""
    generated_at: str = ""
