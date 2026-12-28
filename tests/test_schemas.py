
import pytest
from pydantic import ValidationError

from src.models.schemas import (
    ProjectProfile,
    BillingRecord,
    BillingRecords,
)


def test_valid_project_profile():
    profile = ProjectProfile(
        name="Healthcare Appointment Booking Platform",
        budget_inr_per_month=90000,
        description="A platform for booking healthcare appointments.",
        tech_stack={
            "frontend": "React",
            "backend": "Node.js",
            "database": "PostgreSQL",
            "proxy": "Nginx",
            "hosting": "AWS",
        },
        non_functional_requirements=[
            "Scalability",
            "Cost efficiency",
            "Uptime monitoring",
        ],
    )

    assert profile.name == "Healthcare Appointment Booking Platform"
    assert profile.budget_inr_per_month == 90000


def test_invalid_project_profile_rejects_zero_budget():
    with pytest.raises(ValidationError):
        ProjectProfile(
            name="Test Project",
            budget_inr_per_month=0,
            description="A test project.",
            tech_stack={},
            non_functional_requirements=[],
        )


def test_valid_billing_record():
    record = BillingRecord(
        month="2026-12",
        service="Compute",
        resource_id="compute-001",
        region="ap-south-1",
        usage_type="Virtual machine",
        usage_quantity=100,
        unit="hours",
        cost_inr=5000,
        desc="Monthly compute usage",
    )

    assert record.service == "Compute"
    assert record.cost_inr == 5000


def test_billing_requires_valid_month():
    with pytest.raises(ValidationError):
        BillingRecord(
            month="December-2026",
            service="Compute",
            resource_id="compute-001",
            region="ap-south-1",
            usage_type="Virtual machine",
            usage_quantity=100,
            unit="hours",
            cost_inr=5000,
            desc="Monthly compute usage",
        )


def test_billing_records_reject_fewer_than_12_records():
    with pytest.raises(ValidationError):
        BillingRecords(root=[])


def test_billing_records_reject_more_than_20_records():
    record = {
        "month": "2026-12",
        "service": "Compute",
        "resource_id": "compute-001",
        "region": "ap-south-1",
        "usage_type": "Virtual machine",
        "usage_quantity": 100,
        "unit": "hours",
        "cost_inr": 5000,
        "desc": "Monthly compute usage",
    }

    with pytest.raises(ValidationError):
        BillingRecords(root=[record] * 21)
