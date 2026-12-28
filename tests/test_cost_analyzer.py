
import json
from unittest.mock import patch

from src.modules import cost_analyzer


def test_cost_analyzer_calculates_costs_and_saves_report():

    profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000,
    }

    billing = [
        {
            "month": "2026-12",
            "service": "Compute",
            "cost_inr": 10000,
        },
        {
            "month": "2026-12",
            "service": "Database",
            "cost_inr": 3000,
        },
        {
            "month": "2026-12",
            "service": "Database",
            "cost_inr": 2000,
        },
    ]

    recommendations = []

    for number in range(6):
        recommendations.append({
            "title": f"Recommendation {number + 1}",
            "description": "Reduce unnecessary cloud spending.",
            "estimated_monthly_savings_inr": 500,
            "risk_level": "Low",
            "risks": ["Possible performance impact."],
            "implementation_steps": ["Review resource usage."],
            "applicable_clouds": ["AWS", "Azure", "Google Cloud"],
        })

    ai_response = json.dumps({
        "recommendations": recommendations,
        "summary": "Test optimization summary.",
    })

    with patch.object(
        cost_analyzer,
        "load_json",
        side_effect=[profile, billing]
    ), patch.object(
        cost_analyzer,
        "generate_response",
        return_value=ai_response
    ), patch.object(
        cost_analyzer,
        "save_json"
    ) as mock_save:

        report = cost_analyzer.analyze_cloud_costs()

    assert report["total_monthly_cost_inr"] == 15000
    assert report["monthly_budget_inr"] == 12000
    assert report["budget_variance_inr"] == 3000
    assert report["is_over_budget"] is True

    assert report["service_costs"]["Compute"] == 10000
    assert report["service_costs"]["Database"] == 5000

    assert report["high_cost_services"] == [
        "Compute",
        "Database",
    ]

    assert len(report["recommendations"]) == 6

    mock_save.assert_called_once()


def test_cost_analyzer_rejects_invalid_ai_response():

    profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000,
    }

    billing = [
        {
            "month": "2026-12",
            "service": "Compute",
            "cost_inr": 10000,
        },
        {
            "month": "2026-12",
            "service": "Database",
            "cost_inr": 2000,
        },
    ]

    with patch.object(
        cost_analyzer,
        "load_json",
        side_effect=[profile, billing]
    ), patch.object(
        cost_analyzer,
        "generate_response",
        return_value="This is not valid JSON"
    ), patch.object(
        cost_analyzer,
        "save_json"
    ) as mock_save:

        import pytest

        with pytest.raises(ValueError, match="AI recommendation validation failed"):
            cost_analyzer.analyze_cloud_costs()

        mock_save.assert_not_called()


def test_cost_analyzer_rejects_invalid_recommendations():

    profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000,
    }

    billing = [
        {
            "month": "2026-12",
            "service": "Compute",
            "cost_inr": 10000,
        },
    ]

    invalid_recommendations = [
        {
            "title": "Invalid recommendation",
            "description": "Test description",
            "estimated_monthly_savings_inr": 500,
            "risk_level": "Critical",
            "risks": [],
            "implementation_steps": [],
            "applicable_clouds": ["AWS"],
        }
        for _ in range(6)
    ]

    ai_response = json.dumps({
        "recommendations": invalid_recommendations,
        "summary": "Test summary",
    })

    with patch.object(
        cost_analyzer,
        "load_json",
        side_effect=[profile, billing]
    ), patch.object(
        cost_analyzer,
        "generate_response",
        return_value=ai_response
    ), patch.object(
        cost_analyzer,
        "save_json"
    ) as mock_save:

        import pytest

        with pytest.raises(ValueError, match="Cost optimization report validation failed"):
            cost_analyzer.analyze_cloud_costs()

        mock_save.assert_not_called()
