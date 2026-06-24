import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from app.prompts.coo_prompt import SYSTEM_PROMPT
import re

load_dotenv()

client = OpenAI(
    api_key = os.getenv("GROQ_API_KEY"),
    base_url  = "https://api.groq.com/openai/v1"
)

def generate_plan(goal: str):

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

    content = response.choices[0].message.content

    print("\n=== RAW LLM RESPONSE ===")
    print(content)

    # Remove markdown code fences
    content = re.sub(r"```json", "", content)
    content = re.sub(r"```", "", content)

    content = content.strip()

    print("\n=== CLEANED RESPONSE ===")
    print(content)

    plan_dict = json.loads(content)

    print(type(plan_dict))

    return plan_dict