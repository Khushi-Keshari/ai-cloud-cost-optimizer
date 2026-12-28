
import json
from pydantic import ValidationError

from src.llm.client import generate_response
from src.config import DESCRIPTION_FILE, PROFILE_FILE
from src.utils.file_handler import load_text, save_json
from src.models.schemas import ProjectProfile


def generate_project_profile():

    project_description = load_text(DESCRIPTION_FILE)

    system_prompt = """
    You are an expert cloud architect.

    Extract project information from the user's description.

    Return ONLY valid JSON.
    Do not include Markdown code fences or explanations.

    Follow this exact structure:

    {
        "name": "Project name",
        "budget_inr_per_month": 50000,
        "description": "Short project description",
        "tech_stack": {
            "frontend": "Technology",
            "backend": "Technology",
            "database": "Technology",
            "storage": "Technology",
            "proxy": "Technology",
            "hosting": "Cloud provider"
        },
        "non_functional_requirements": [
            "Requirement 1",
            "Requirement 2"
        ]
    }

    Rules:
    - Extract information only from the description.
    - Do not invent missing technologies or requirements.
    - budget_inr_per_month must be a positive integer.
    - Use null for unavailable technology values.
    - Return JSON only.
    """

    user_prompt = f"""
    Analyze this project description:

    {project_description}

    Generate the structured project profile.
    """

    response = generate_response(
        system_prompt=system_prompt,
        user_prompt=user_prompt
    )

    try:
        profile = ProjectProfile.model_validate_json(response)

    except ValidationError as error:
        raise ValueError(
            f"Project profile validation failed:\n{error}"
        ) from error

    profile_data = profile.model_dump()

    save_json(PROFILE_FILE, profile_data)

    print("\nProject profile generated successfully!")
    print(json.dumps(profile_data, indent=4, ensure_ascii=False))

    return profile_data
