import json
from decimal import Decimal

from pydantic import ValidationError

from src.config import PROFILE_FILE, BILLING_FILE, REPORT_FILE
from src.utils.file_handler import load_json, save_json
from src.llm.client import generate_response
from src.models.schemas import CostOptimizationReport

def analyze_cloud_costs():

    project_profile = load_json(PROFILE_FILE)

    billing_records = load_json(BILLING_FILE)

    print("Analyzing cloud infrastructure costs...")


    total_cost = sum(
        Decimal(str(record["cost_inr"]))
        for record in billing_records
    )

    service_costs = {}

    for record in billing_records:
        service = record["service"]
        cost = Decimal(str(record["cost_inr"]))

        if service not in service_costs:
            service_costs[service] = Decimal("0")

        service_costs[service] += cost

    monthly_budget = Decimal(
        str(project_profile["budget_inr_per_month"])
    )

    budget_variance = total_cost - monthly_budget

    is_over_budget = total_cost > monthly_budget

    sorted_services = sorted(
        service_costs.items(),
        key=lambda item: item[1],
        reverse=True
    )

    high_cost_services = [
        service
        for service, cost in sorted_services[:3]
    ]

    service_costs_data = {
        service: float(cost)
        for service, cost in service_costs.items()
    }

    total_cost_data = float(total_cost)
    monthly_budget_data = float(monthly_budget)
    budget_variance_data = float(budget_variance)

    system_prompt = """
    You are an expert cloud cost optimization consultant.

    Analyze the provided cloud project profile and
    synthetic billing data.

    Generate practical and realistic cloud cost
    optimization recommendations.

    Return ONLY valid JSON.
    Do not include Markdown code fences or explanations.

    Follow this exact structure:

    {
        "recommendations": [
            {
                "title": "Recommendation title",
                "description": "Explanation",
                "estimated_monthly_savings_inr": 1000,
                "risk_level": "Low",
                "risks": [
                    "Possible risk"
                ],
                "implementation_steps": [
                    "Step 1",
                    "Step 2"
                ],
                "applicable_clouds": [
                    "AWS",
                    "Azure",
                    "Google Cloud"
                ]
            }
        ],
        "summary": "Overall optimization summary"
    }

    Rules:
    - Generate 6 to 10 recommendations.
    - Consider the actual service costs.
    - Prioritize expensive services.
    - Consider the project's technology stack.
    - Keep recommendations practical and actionable.
    - Include estimated monthly savings in INR.
    - Do not invent existing infrastructure resources.
    - Explain risks and implementation steps.
    - Include relevant multi-cloud alternatives.
    - Do not change the actual billing calculations.
    - Return valid JSON only.
    """

    user_prompt = f"""
    Analyze the following cloud infrastructure costs.

    PROJECT PROFILE:
    {json.dumps(project_profile, indent=4, ensure_ascii=False)}

    BILLING RECORDS:
    {json.dumps(billing_records, indent=4, ensure_ascii=False)}

    CALCULATED FINANCIAL SUMMARY:
    Total monthly cost: ₹{total_cost_data:,.2f}
    Monthly budget: ₹{monthly_budget_data:,.2f}
    Budget variance: ₹{budget_variance_data:,.2f}
    Over budget: {is_over_budget}

    SERVICE-WISE COSTS:
    {json.dumps(service_costs_data, indent=4)}

    HIGHEST COST SERVICES:
    {json.dumps(high_cost_services, indent=4)}

    Based on this information:
    1. Identify inefficient or expensive infrastructure usage.
    2. Suggest practical cost optimization measures.
    3. Estimate potential monthly savings for each measure.
    4. Explain implementation risks.
    5. Provide clear implementation steps.
    6. Include relevant AWS, Azure, and Google Cloud alternatives.

    Return only valid JSON matching the required structure.
    """

    response = generate_response(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        max_tokens=6000,
        temperature=0.2
    )

    try:
        ai_data = json.loads(response)

        recommendations = ai_data["recommendations"]
        summary = ai_data["summary"]

        if not isinstance(recommendations, list):
            raise ValueError("Recommendations must be a list.")

        if not isinstance(summary, str):
            raise ValueError("Summary must be a string.")

    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise ValueError(
            f"AI recommendation validation failed: {error}"
        ) from error

    total_savings = sum(
        Decimal(str(item["estimated_monthly_savings_inr"]))
        for item in recommendations
    )

    projected_cost = Decimal(str(total_cost_data)) - total_savings

    savings_percentage = (
        (total_savings / Decimal(str(total_cost_data))) * 100
        if total_cost_data > 0
        else Decimal("0")
    )

    summary = (
        f"By implementing the {len(recommendations)} recommended "
        f"cost optimization strategies, the platform has an estimated "
        f"combined monthly savings of ₹{total_savings:,.2f} "
        f"({savings_percentage:.2f}% of current spend). "
        f"This could reduce the monthly cost from "
        f"₹{total_cost_data:,.2f} to approximately "
        f"₹{projected_cost:,.2f}, compared with the monthly budget of "
        f"₹{monthly_budget_data:,.2f}. "
        f"Actual savings may vary depending on implementation, "
        f"resource utilization, and potential overlap between recommendations. "
        f"Changes should be tested and monitored to maintain "
        f"availability, scalability, and security."
    )


    report_data = {
        "project_name": project_profile["name"],
        "billing_month": billing_records[0]["month"],
        "total_monthly_cost_inr": total_cost_data,
        "monthly_budget_inr": monthly_budget_data,
        "budget_variance_inr": budget_variance_data,
        "is_over_budget": is_over_budget,
        "service_costs": service_costs_data,
        "high_cost_services": high_cost_services,
        "recommendations": recommendations,
        "summary": summary
    }

    try:
        validated_report = CostOptimizationReport.model_validate(
            report_data
        )

    except ValidationError as error:
        raise ValueError(
            f"Cost optimization report validation failed:\n{error}"
        ) from error

    final_report = validated_report.model_dump()

    save_json(REPORT_FILE, final_report)

    print("\nCost optimization report generated successfully!")

    print(f"\nProject: {project_profile['name']}")
    print(f"Total monthly cost: ₹{total_cost:,.2f}")
    print(f"Monthly budget: ₹{monthly_budget:,.2f}")
    print(f"Budget variance: ₹{budget_variance:,.2f}")

    print("\nService-wise costs:")

    for service, cost in sorted_services:
        print(f"{service}: ₹{cost:,.2f}")

    print("\nHighest cost services:")
    for service in high_cost_services:
        print(service)

    print("\nAI optimization recommendations:")

    for index, recommendation in enumerate(
        final_report["recommendations"],
        start=1
    ):
        print(f"\n{index}. {recommendation['title']}")
        print(
            "Estimated monthly savings: ₹"
            f"{recommendation['estimated_monthly_savings_inr']:,.2f}"
        )
        print(f"Risk level: {recommendation['risk_level']}")

    print("\nSummary:")
    print(final_report["summary"])

    print("\nReport saved successfully!")

    return final_report