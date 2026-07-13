"""Tests for the ICP scorer."""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from discovery.scorer import compute_icp_score


def test_perfect_score():
    signals = {
        "cloud_spend_over_5m": True,
        "multi_cloud": True,
        "finops_hiring": True,
        "kubernetes_at_scale": True,
        "recent_migration": True,
        "no_finops_tool": True,
        "cost_mandate": True,
        "large_org": True,
        "competitor_displacement": True,
    }
    score = compute_icp_score(signals)
    assert score.total == 100
    assert score.color == "green"
    assert "Strong" in score.interpretation


def test_zero_score():
    signals = {
        "cloud_spend_over_5m": False,
        "multi_cloud": False,
        "finops_hiring": False,
    }
    score = compute_icp_score(signals)
    assert score.total == 0
    assert score.color == "red"


def test_medium_score():
    signals = {
        "cloud_spend_over_5m": True,
        "multi_cloud": True,
        "large_org": True,
        "kubernetes_at_scale": True,
    }
    score = compute_icp_score(signals)
    assert score.total == 50
    assert score.color == "orange"


def test_good_score():
    signals = {
        "cloud_spend_over_5m": True,
        "multi_cloud": True,
        "finops_hiring": True,
        "large_org": True,
    }
    score = compute_icp_score(signals)
    assert score.total == 55
    assert score.color == "orange"


if __name__ == "__main__":
    test_perfect_score()
    test_zero_score()
    test_medium_score()
    test_good_score()
    print("✅ All tests pass")
