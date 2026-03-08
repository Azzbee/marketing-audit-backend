import os
import json
from typing import Optional
from anthropic import Anthropic
from prompts.plan_prompt import PLAN_SYSTEM_PROMPT, PLAN_USER_PROMPT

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


async def generate_content_plan(url: str, audit_result: dict) -> dict:
    """
    Use Claude to generate a 30-day content plan based on the audit.
    """
    client = get_client()

    # Extract key info from audit for the prompt
    weaknesses = []
    for fix in audit_result.get("priorityFixes", [])[:3]:
        weaknesses.append(f"- {fix['title']}: {fix['problem']}")

    user_prompt = PLAN_USER_PROMPT.format(
        url=url,
        audit_summary=audit_result.get("summary", ""),
        brand_roast=audit_result.get("brandRoast", ""),
        positioning_score=audit_result.get("scores", {}).get("positioning", {}).get("score", 50),
        weaknesses="\n".join(weaknesses) if weaknesses else "No major weaknesses identified"
    )

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=8192,
        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        system=PLAN_SYSTEM_PROMPT
    )

    # Extract the response text
    response_text = message.content[0].text

    # Parse JSON from response
    if "```json" in response_text:
        response_text = response_text.split("```json")[1].split("```")[0]
    elif "```" in response_text:
        response_text = response_text.split("```")[1].split("```")[0]

    try:
        content_plan = json.loads(response_text.strip())
        return content_plan
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}")
        print(f"Response was: {response_text[:500]}")
        raise ValueError("Failed to parse content plan response as JSON")
