import os
import json
from typing import Optional
from anthropic import Anthropic
from prompts.audit_prompt import AUDIT_SYSTEM_PROMPT, AUDIT_USER_PROMPT

_client: Optional[Anthropic] = None


def get_client() -> Anthropic:
    """Lazily initialize the Anthropic client."""
    global _client
    if _client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY", "")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY environment variable is required")
        _client = Anthropic(api_key=api_key)
    return _client


async def analyze_website(url: str, scraped_data: dict) -> dict:
    """
    Use Claude to analyze the scraped website data and generate an audit.
    """
    client = get_client()

    user_prompt = AUDIT_USER_PROMPT.format(
        url=url,
        scraped_data=json.dumps(scraped_data, indent=2)
    )

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        system=AUDIT_SYSTEM_PROMPT
    )

    # Extract the response text
    response_text = message.content[0].text

    # Parse JSON from response
    # Handle potential markdown code blocks
    if "```json" in response_text:
        response_text = response_text.split("```json")[1].split("```")[0]
    elif "```" in response_text:
        response_text = response_text.split("```")[1].split("```")[0]

    try:
        audit_result = json.loads(response_text.strip())
        return audit_result
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        print(f"Response was: {response_text[:500]}")
        raise ValueError("Failed to parse audit response as JSON")
