
import json
from unittest.mock import patch

import pytest

from src.modules import billing_generator


def create_valid_billing_records():
    """Create 12 valid sample billing records for testing."""

    records = []

    for number in range(12):
        records.append({
            "month": "2026-12",
            "service": "Compute",
            "resource_id": f"resource-{number + 1}",
            "region": "ap-south-1",
            "usage_type": "On-Demand",
            "usage_quantity": 10.0,
            "unit": "hours",
            "cost_inr": 500.0,
            "desc": "Test cloud resource usage"
        })

    return records


def test_billing_generator_creates_and_saves_valid_billing():

    profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000
    }

    billing_records = create_valid_billing_records()

    ai_response = json.dumps(billing_records)

    with patch.object(
        billing_generator,
        "load_json",
        return_value=profile
    ), patch.object(
        billing_generator,
        "generate_response",
        return_value=ai_response
    ), patch.object(
        billing_generator,
        "save_json"
    ) as mock_save:

        billing_generator.generate_synthetic_billing()

        mock_save.assert_called_once()


def test_billing_generator_rejects_invalid_json():

    profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000
    }

    with patch.object(
        billing_generator,
        "load_json",
        return_value=profile
    ), patch.object(
        billing_generator,
        "generate_response",
        return_value="This is not valid JSON"
    ), patch.object(
        billing_generator,
        "save_json"
    ) as mock_save:

        with pytest.raises(ValueError):
            billing_generator.generate_synthetic_billing()

        mock_save.assert_not_called()


def test_billing_generator_rejects_fewer_than_12_records():

    profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000
    }

    invalid_records = create_valid_billing_records()[:11]

    ai_response = json.dumps(invalid_records)

    with patch.object(
        billing_generator,
        "load_json",
        return_value=profile
    ), patch.object(
        billing_generator,
        "generate_response",
        return_value=ai_response
    ), patch.object(
        billing_generator,
        "save_json"
    ) as mock_save:

        with pytest.raises(ValueError):
            billing_generator.generate_synthetic_billing()

        mock_save.assert_not_called()
