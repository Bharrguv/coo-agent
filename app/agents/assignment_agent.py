import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """
You are a startup COO.

Assign each task to the most appropriate owner.

Possible owners:
- Founder
- Frontend Engineer
- Backend Engineer
- AI Engineer
- DevOps Engineer
- Product Manager
- Marketing Manager
- Sales Manager

Return ONLY JSON:

{
    "owner": "",
    "reason": ""
}
"""


def assign_task(task_title:str, task_description: str):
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
                "content": f"""
                Task: {task_title}

                Description:
                {task_description}
                """
            }
        ]
    )

    content = response.choices[0].message.content
    content = content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "")
        content = content.replace("```", "")
        content = content.strip()
    return json.loads(content)