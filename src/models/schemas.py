
from pydantic import BaseModel, Field, ConfigDict, RootModel

from typing import Literal

class ProjectProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1)
    budget_inr_per_month: int = Field(gt=0)
    description: str = Field(min_length=1)
    tech_stack: dict[str, str | None]
    non_functional_requirements: list[str]



class BillingRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")

    month: str = Field(pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    service: str = Field(min_length=1)
    resource_id: str = Field(min_length=1)
    region: str = Field(min_length=1)
    usage_type: str = Field(min_length=1)
    usage_quantity: float = Field(gt=0)
    unit: str = Field(min_length=1)
    cost_inr: float = Field(ge=0)
    desc: str = Field(min_length=1)



class BillingRecords(RootModel[list[BillingRecord]]):
    root: list[BillingRecord] = Field(min_length=12, max_length=20)


class OptimizationRecommendation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    estimated_monthly_savings_inr: float = Field(ge=0)
    risk_level: Literal["Low", "Medium", "High"]
    risks: list[str]
    implementation_steps: list[str]
    applicable_clouds: list[str]


class CostOptimizationReport(BaseModel):
    model_config = ConfigDict(extra="forbid")

    project_name: str = Field(min_length=1)
    billing_month: str = Field(
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    )
    total_monthly_cost_inr: float = Field(ge=0)
    monthly_budget_inr: float = Field(gt=0)
    budget_variance_inr: float
    is_over_budget: bool
    service_costs: dict[str, float]
    high_cost_services: list[str]
    recommendations: list[OptimizationRecommendation] = Field(
        min_length=6,
        max_length=10
    )
    summary: str = Field(min_length=1)