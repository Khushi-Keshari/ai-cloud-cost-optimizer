
from pathlib import Path
from unittest.mock import patch, MagicMock

from src.modules import project_manager


def test_project_exists_returns_true():
    with patch.object(
        Path,
        "exists",
        return_value=True
    ):
        assert project_manager.project_exists() is True


def test_project_exists_returns_false():
    with patch.object(
        Path,
        "exists",
        return_value=False
    ):
        assert project_manager.project_exists() is False


def test_validate_project_data_returns_false_for_missing_file():

    missing_file = Path("missing_file.json")

    with patch.object(
        Path,
        "exists",
        return_value=False
    ):
        result = project_manager.validate_project_data(
            [missing_file]
        )

    assert result is False


def test_clear_billing_and_report():

    with patch.object(
        project_manager,
        "BILLING_FILE",
        MagicMock()
    ) as mock_billing, patch.object(
        project_manager,
        "REPORT_FILE",
        MagicMock()
    ) as mock_report:

        mock_billing.exists.return_value = True
        mock_report.exists.return_value = True

        project_manager.clear_billing_and_report()

        mock_billing.unlink.assert_called_once()
        mock_report.unlink.assert_called_once()
