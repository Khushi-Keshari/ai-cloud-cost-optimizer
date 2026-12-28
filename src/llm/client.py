
import requests

from src.config import LLM_API_KEY, LLM_MODEL

API_URL = "https://api.groq.com/openai/v1/chat/completions"


def generate_response(
    system_prompt,
    user_prompt,
    max_tokens=1500,
    temperature=0.2
):
    """Send a prompt to Groq and return the model's text response."""

    if not LLM_API_KEY:
        raise RuntimeError(
            "LLM_API_KEY is missing. Check your .env file."
        )

    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": LLM_MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "temperature": temperature,
        "max_tokens": max_tokens,
        # "reasoning": {
        #     "effort" : "low"
        # }
    }

    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=90
        )

        if response.status_code >= 400:
            raise RuntimeError(
                f"LLM API returned HTTP {response.status_code}. "
                f"Details: {response.text[:1000]}"
            )

        result = response.json()

        # Check whether LLM returned an API error
        api_error = result.get("error")

        if api_error:
            raise RuntimeError(
                f"LLM API error: {api_error}"
            )

        # Read the model's response
        choices = result.get("choices", [])

        if not choices:
            raise RuntimeError(
                f"No choices returned by LLM. "
                f"Response ID: {result.get('id', 'Unavailable')}"
            )

        choice = choices[0]
        message = choice.get("message") or {}
        content = message.get("content")

        # Diagnose an empty response
        if not content:
            raise RuntimeError(
                "The model returned an empty response. "
                f"Model: {result.get('model', 'Unknown')}, "
                f"Provider: {result.get('provider', 'Unknown')}, "
                f"Finish reason: {choice.get('finish_reason', 'Unknown')}, "
                f"Usage: {result.get('usage', {})}, "
                f"Response ID: {result.get('id', 'Unavailable')}"
            )

        return content

    except requests.Timeout as error:
        raise RuntimeError(
            "LLM request timed out. Please try again."
        ) from error

    except requests.RequestException as error:
        raise RuntimeError(
            f"Could not connect to LLM: {error}"
        ) from error

    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise RuntimeError(
            f"Could not read the LLM response: {error}"
        ) from error
