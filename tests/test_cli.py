
from unittest.mock import patch

from src import cli


def test_generate_profile_requires_description():

    with patch.object(
        cli,
        "validate_project_data",
        return_value=False
    ), patch.object(
        cli,
        "generate_project_profile"
    ) as mock_generate:

        cli.generate_profile()

        mock_generate.assert_not_called()


def test_generate_billing_requires_profile():

    with patch.object(
        cli,
        "validate_project_data",
        return_value=False
    ), patch.object(
        cli,
        "generate_synthetic_billing"
    ) as mock_generate:

        cli.generate_billing()

        mock_generate.assert_not_called()


def test_complete_report_stops_without_description():

    with patch.object(
        cli,
        "validate_project_data",
        return_value=False
    ), patch.object(
        cli,
        "generate_project_profile"
    ) as mock_profile, patch.object(
        cli,
        "generate_synthetic_billing"
    ) as mock_billing, patch.object(
        cli,
        "analyze_cloud_costs"
    ) as mock_analyze:

        cli.generate_complete_report()

        mock_profile.assert_not_called()
        mock_billing.assert_not_called()
        mock_analyze.assert_not_called()


def test_complete_report_skips_existing_profile_and_billing():

    with patch.object(
        cli,
        "validate_project_data",
        return_value=True
    ), patch(
        "pathlib.Path.exists",
        return_value=True
    ), patch.object(
        cli,
        "generate_project_profile"
    ) as mock_profile, patch.object(
        cli,
        "generate_synthetic_billing"
    ) as mock_billing, patch.object(
        cli,
        "analyze_cloud_costs"
    ) as mock_analyze:

        cli.generate_complete_report()

        mock_profile.assert_not_called()
        mock_billing.assert_not_called()
        mock_analyze.assert_called_once()
