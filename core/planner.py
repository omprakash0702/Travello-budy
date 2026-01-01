import json
from core.llm import call_llm
from core.prompt import SYSTEM_PROMPT

def generate_plan(data: dict) -> dict:
    user_prompt = json.dumps(data, indent=2)

    raw = call_llm(SYSTEM_PROMPT, user_prompt)

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {
            "status": "NOT_POSSIBLE",
            "summary": "AI returned invalid response. Please retry.",
            "days": {},
            "hotels": [],
            "restaurants": [],
            "transport": "",
            "budget": {}
        }
