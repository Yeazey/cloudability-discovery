# Cloudability Discovery Intelligence

**Sales discovery dashboard generator for IBM Cloudability sellers.**

Researches any company using public web data, scores them against the Ideal Customer Profile (ICP), estimates cloud spend, and generates a professional 7-tab HTML dashboard with tailored discovery questions and competitive positioning.

---

## 🤖 AI Agent Instructions (READ THIS FIRST)

This tool is designed to be operated by an AI agent with web search capabilities. **The agent performs the research, this code generates the dashboard.**

### Workflow for AI Agents

```
1. User says: "Run discovery on [Company]"
2. Agent runs web searches (see queries.py for the 12 search templates)
3. Agent optionally deep-fetches 2-3 pages for detail
4. Agent assembles research into a JSON structure (see schema below)
5. Agent writes JSON to a file
6. Agent runs: `uv run cldy-discovery research.json --open`
7. Dashboard opens in browser
```

### Quick Start (for agents)

```bash
cd /path/to/cloudability-discovery
uv sync
uv run cldy-discovery examples/sample-input.json --open
```

### The 12 Research Queries

Run these web searches, substituting `{company}` with the target company name. Run them in parallel batches for speed:

**Batch 1 — Company Basics + Cloud:**
1. `"{company}" revenue employees industry cloud`
2. `"{company}" "AWS" OR "Azure" OR "GCP" OR "cloud" annual report OR 10-K`
3. `"{company}" earnings call cloud OR AI OR infrastructure 2025 OR 2026`

**Batch 2 — FinOps Signals + Tech:**
4. `"{company}" FinOps OR "cloud cost" OR "cloud financial management" job`
5. `"{company}" Snowflake OR Databricks OR Kubernetes OR Terraform OR "multi-cloud"`
6. `"{company}" "CloudHealth" OR "Cloudability" OR "Kubecost" OR "Flexera" OR "Spot.io"`

**Batch 3 — Strategy + Migration:**
7. `"{company}" cloud migration OR digital transformation 2025 OR 2026`
8. `"{company}" CTO OR CIO OR "VP Engineering" OR "VP Infrastructure" cloud`
9. `"{company}" "cost reduction" OR "operational efficiency" OR "margin improvement"`

**Batch 4 — Ecosystem + Depth:**
10. `"{company}" Deloitte OR Accenture OR Capgemini consulting cloud`
11. `"{company}" site:sec.gov OR "SEC filing" "cloud computing" OR "hosting"`
12. `"{company}" G2 OR Gartner "cloud cost" OR "FinOps" OR "cloud management"`

### Deep Fetch (Conditional, 2-3 pages max)

After the 12 searches, fetch up to 3 pages for deeper intelligence:
- **If public company:** Fetch the most recent 10-K or earnings transcript. Search for cloud/hosting/infrastructure/AWS/Azure/GCP/AI keywords.
- **If careers page found:** Fetch to scan for FinOps/cloud cost roles.
- **If recent press release about cloud strategy:** Fetch for detail.

---

## 📋 Input JSON Schema

The agent must produce a JSON file matching this structure. All fields are optional except `company.name`:

```json
{
  "company": {
    "name": "Acme Corp",
    "ticker": "ACME",
    "website": "https://acme.com",
    "industry": "technology_saas",
    "revenue": "$2.5B",
    "revenue_numeric": 2.5,
    "employees": 5000,
    "hq_location": "San Francisco, CA",
    "founded": "2010",
    "ownership": "Public (NYSE: ACME)",
    "description": "Acme provides cloud-based widgets to enterprise customers.",
    "market_cap": "$15B"
  },
  "icp_score": {
    "total": 75,
    "breakdown": {
      "Estimated cloud spend >$5M/year": 20,
      "Multi-cloud confirmed": 15,
      "Kubernetes at scale": 10,
      "Large org (>2000 employees)": 5
    },
    "interpretation": "🟡 Good fit — worth exploring",
    "color": "yellow"
  },
  "cloud_spend": {
    "low_estimate": 150,
    "high_estimate": 250,
    "methodology": "revenue_based",
    "confidence": "medium",
    "evidence": [
      "Revenue-based: $2.5B × 12% IT × 70% cloud = $210M",
      "Employee-based: 5,000 × $20K = $100M"
    ],
    "providers_confirmed": ["AWS", "Azure"],
    "providers_likely": ["GCP"],
    "commitment_signals": ["3-year AWS EDP mentioned in 10-K"]
  },
  "hypothesis": {
    "statement": "Acme is likely overspending on cloud by 20-30% due to multi-cloud complexity and lack of unified cost visibility.",
    "trigger": "They just posted for a FinOps Lead, suggesting they're building the practice now.",
    "evidence": ["Multi-cloud confirmed", "FinOps role posted", "No existing tool detected"]
  },
  "finops_maturity": "Walk",
  "tech_signals": [
    {"category": "cloud_provider", "name": "AWS", "status": "confirmed", "source": "10-K filing"},
    {"category": "container", "name": "Kubernetes (EKS)", "status": "confirmed", "source": "Job posting"},
    {"category": "iac", "name": "Terraform", "status": "likely", "source": "DevOps job posting"},
    {"category": "ai_ml", "name": "SageMaker", "status": "confirmed", "source": "Press release"}
  ],
  "finops_signals": [
    {"signal_type": "job_posting", "description": "Hiring FinOps Lead", "strength": "high", "source": "LinkedIn", "url": null}
  ],
  "competitors": [
    {"tool_name": "AWS Cost Explorer", "detection_source": "job_posting", "displacement_angle": "Single cloud only — no multi-cloud normalization", "url": null}
  ],
  "executives": [
    {"title": "CTO", "name": "Jane Smith", "relevance": "Owns infrastructure decisions"},
    {"title": "CFO", "name": "Bob Johnson", "relevance": "Drives cost efficiency mandate"}
  ],
  "recent_news": [
    "Q2 2026: Announced cloud migration from on-prem data centers",
    "May 2026: Hired new CIO from AWS"
  ],
  "discovery_questions": [
    "How do you currently allocate cloud costs across your product teams?",
    "What tools are you using today for cloud cost visibility?",
    "Who owns the cloud budget — finance, engineering, or a shared team?"
  ],
  "value_props": [
    {"signal": "Multi-cloud (AWS + Azure)", "positioning": "Unified visibility across both clouds in one platform"},
    {"signal": "Kubernetes at scale", "positioning": "IBM owns Kubecost — container cost allocation to namespace/pod level"}
  ],
  "objections": [
    {"objection": "We use AWS Cost Explorer", "response": "Great for AWS-only visibility. But with Azure growing, you'll need a unified view. How much time do you spend reconciling?"},
    {"objection": "We built our own dashboards", "response": "How many FTEs maintain them? That's engineering capacity you could redirect to product."}
  ],
  "recommended_next_step": "Request a 30-minute technical conversation with their VP Infrastructure focused on container cost allocation."
}
```

---

## 🧮 ICP Scoring Guide

Score the prospect 0-100 based on these signals:

| Signal | Points | How to Detect |
|--------|--------|---------------|
| Estimated cloud spend >$5M/year | +20 | Revenue × industry ratio × cloud % |
| Multi-cloud confirmed (2+ providers) | +15 | Searches 2, 5, 7 |
| FinOps/cloud cost roles hiring NOW | +15 | Search 4 |
| Kubernetes / containers at scale | +10 | Search 5, job postings |
| Recent cloud migration (last 12mo) | +10 | Searches 7, 3 |
| No FinOps tool OR native tools only | +10 | Search 6 returns nothing |
| Cost reduction mandate (CEO/CFO) | +10 | Searches 3, 9 |
| Large org (>2000 employees) | +5 | Search 1 |
| Using a competitor tool | +5 | Search 6 finds competitor |

**Interpretation:** 80-100 🟢 Strong | 60-79 🟡 Good | 40-59 🟠 Moderate | 0-39 🔴 Weak

---

## 💰 Cloud Spend Estimation

Use the `discovery.estimator` module or estimate manually:

| Industry | IT % of Revenue | Cloud Adoption % |
|----------|----------------|-----------------|
| Technology / SaaS | 10-15% | 60-80% |
| Financial Services | 7-10% | 30-50% |
| Healthcare | 4-6% | 25-40% |
| Retail / E-commerce | 3-5% | 40-60% |
| Manufacturing | 2-3% | 20-35% |
| Media / Entertainment | 5-8% | 50-70% |

**Formula:** `Annual Revenue × IT Spend % × Cloud Adoption % = Estimated Cloud Spend`

---

## 🏗️ Project Structure

```
cloudability-discovery/
├── README.md              ← You are here (agent instructions)
├── pyproject.toml         ← Python project config (use `uv sync` to install)
├── examples/
│   └── sample-input.json  ← Example input for testing
├── src/discovery/
│   ├── __init__.py
│   ├── cli.py             ← CLI entry point (cldy-discovery command)
│   ├── models.py          ← Data models (DiscoveryBrief, CompanyProfile, etc.)
│   ├── queries.py         ← Search query templates (12 queries in 4 batches)
│   ├── scorer.py          ← ICP scoring engine (0-100)
│   ├── estimator.py       ← Cloud spend estimation (3 methods)
│   ├── competitive.py     ← Competitive intel & objection responses
│   ├── html_generator.py  ← Jinja2 HTML renderer
│   └── templates/
│       └── dashboard.html.j2  ← 7-tab HTML dashboard template
└── tests/
    └── test_scorer.py     ← Unit tests
```

---

## ⚡ Running Locally

```bash
# Install dependencies
uv sync

# Generate from pre-built JSON research
uv run cldy-discovery examples/sample-input.json --open

# Or use as a library in Python
python -c "
from discovery.scorer import compute_icp_score
score = compute_icp_score({'cloud_spend_over_5m': True, 'multi_cloud': True})
print(f'ICP Score: {score.total}')
"
```

---

## 📤 Output

The tool generates a single self-contained HTML file with:
- 7 tabs (Executive Brief, Cloud Spend, Tech Footprint, FinOps Signals, Competitive, Fundamentals, Talking Points)
- PDF export button (uses browser print)
- ICP score badge (color-coded)
- Professional styling (no external dependencies)
- Print-optimized CSS for PDF generation

---

## 🔑 No API Keys Required

This tool uses **only public data** via web search. No Cloudability API access, no MCP servers, no paid APIs needed. The AI agent performing the research provides the intelligence through its own web search capabilities.
