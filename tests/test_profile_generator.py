import json
from unittest.mock import patch

import pytest

from src.modules import profile_generator


def test_profile_generator_creates_and_saves_valid_profile():

    ai_profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 12000,
        "description": "A healthcare appointment booking platform.",
        "tech_stack": {
            "frontend": "React",
            "backend": "Python",
            "database": "PostgreSQL",
            "proxy": "Nginx",
            "hosting": "AWS"
        },
        "non_functional_requirements": [
            "Scalability",
            "Security",
            "High availability"
        ]
    }

    with patch.object(
        profile_generator,
        "load_text",
        return_value="A healthcare appointment booking platform."
    ), patch.object(
        profile_generator,
        "generate_response",
        return_value=json.dumps(ai_profile)
    ), patch.object(
        profile_generator,
        "save_json"
    ) as mock_save:

        result = profile_generator.generate_project_profile()

    assert result["name"] == "Test Healthcare Platform"
    assert result["budget_inr_per_month"] == 12000
    assert result["tech_stack"]["database"] == "PostgreSQL"

    mock_save.assert_called_once()

def test_profile_generator_rejects_invalid_profile():

    invalid_profile = {
        "name": "Test Healthcare Platform",
        "budget_inr_per_month": 0,
        "description": "Test project",
        "tech_stack": {},
        "non_functional_requirements": []
    }

    with patch.object(
        profile_generator,
        "load_text",
        return_value="Test project"
    ), patch.object(
        profile_generator,
        "generate_response",
        return_value=json.dumps(invalid_profile)
    ), patch.object(
        profile_generator,
        "save_json"
    ) as mock_save:

        with pytest.raises(ValueError):
            profile_generator.generate_project_profile()

        mock_save.assert_not_called()