import os
import json

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """
You are an experienced Startup COO.

Your responsibility is to define measurable KPIs for a startup goal.

Generate realistic business metrics that can be tracked by the founders.

Return ONLY valid JSON.

{
    "kpis":[
        {
            "metric":"",
            "target":"",
            "timeline":""
        }
    ]
}

Do not add markdown.
Do not explain.
Return JSON only.
"""


def generate_kpis(goal: str) -> dict:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": goal
            }
        ]
    )

    content = response.choices[0].message.content.strip()

    print("\n===== KPI AGENT =====")
    print(content)
    print("=====================\n")

    # Remove markdown if the model returns ```json ... ```
    if content.startswith("```"):
        content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

    try:
        return json.loads(content)

    except json.JSONDecodeError:
        raise ValueError(
            f"Invalid JSON returned by KPI Agent:\n\n{content}"
        )