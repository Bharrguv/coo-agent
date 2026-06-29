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

You receive dashboard metrics of a startup.

Analyze the project execution.

Return ONLY valid JSON.

{
    "health":"",
    "completion_score":0,
    "summary":"",
    "bottlenecks":[],
    "recommendations":[]
}

Rules:
- Health must be one of:
    Excellent
    Good
    At Risk
    Critical

- Completion score must be between 0 and 100.
- Base your analysis ONLY on the provided metrics.
- Do not invent data.
- Return JSON only.
"""

def analyze_dashboard(metrics: dict)-> dict:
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
                "content": json.dumps(metrics, indent=2)
            }
        ]
    )

    content = response.choices[0].message.content.strip()

    print("\n =====================INSIGHTS AGENT===================")
    print(content)
    print("=====================================\n")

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
            f"Invalid JSON returned by insights Agent:\n\n{content}"
        )