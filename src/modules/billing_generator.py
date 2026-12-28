import json
from decimal import Decimal

from pydantic import ValidationError

from src.llm.client import generate_response
from src.config import PROFILE_FILE, BILLING_FILE
from src.utils.file_handler import load_json, save_json
from src.models.schemas import BillingRecords

def generate_synthetic_billing():

    project_profile = load_json(PROFILE_FILE)

    print("Generating synthetic cloud billing records...")

    system_prompt = """
    You are an expert cloud cost analyst.

    Generate realistic SYNTHETIC cloud billing records
    based on the project profile provided by the user.

    Return ONLY a valid JSON array.
    Do not include Markdown code fences or explanations.

    Generate between 12 and 20 billing records.

    Every record MUST contain exactly these fields:

    {
        "month": "2026-12",
        "service": "Compute",
        "resource_id": "compute-001",
        "region": "ap-south-1",
        "usage_type": "Virtual machine hours",
        "usage_quantity": 100,
        "unit": "hours",
        "cost_inr": 12000,
        "desc": "Backend application hosting"
    }

    Requirements:
    - Generate 12 to 20 separate records.
    - Use the same billing month for every record.
    - Include compute, database, storage, networking,
      monitoring, and analytics services.
    - Use realistic usage quantities and INR costs.
    - Consider the project's monthly budget.
    - Keep the total monthly cost reasonably close to
      the project's budget.
    - Use the project's actual technology stack.
    - Use AWS-compatible regions when the hosting
      provider is AWS.
    - Generate unique resource IDs.
    - All records must follow the exact JSON structure.
    - Do not invent project requirements.
    - Return only the JSON array.
    """

    user_prompt = f"""
    Generate synthetic cloud billing records for this project.

    Project profile:
    {json.dumps(project_profile, indent=4, ensure_ascii=False)}

    Important instructions:
    - Monthly budget: ₹{project_profile["budget_inr_per_month"]}
    - Generate between 12 and 20 billing records.
    - All costs must be in Indian Rupees (INR).
    - Generate records for one billing month.
    - Include all major infrastructure cost categories.
    - Keep the total cost reasonably close to the monthly budget.

    Return only a valid JSON array.
    """

    response = generate_response(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        max_tokens=6000,
        temperature=0.2
    )
        
    try:
        billing_records = BillingRecords.model_validate_json(response)

    except ValidationError as error:
        raise ValueError(
            f"Billing records validation failed:\n{error}"
        ) from error

    billing_data = [
        record.model_dump()
        for record in billing_records.root
    ]

    total_cost = sum(
        Decimal(str(record["cost_inr"]))
        for record in billing_data
    )

    save_json(BILLING_FILE, billing_data)

    print("\nSynthetic billing records generated successfully!")

    print(f"Number of records: {len(billing_data)}")
    print(f"Total monthly cost: ₹{total_cost:,.2f}")
    print(f"Monthly budget: ₹{project_profile['budget_inr_per_month']:,}")

    print("\nBilling records:")
    print(json.dumps(billing_data, indent=4, ensure_ascii=False))

    return billing_data