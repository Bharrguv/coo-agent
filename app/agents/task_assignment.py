import os
import json
from openai import OpenAI

client = OpenAI(
     api_key=os.getenv("GROQ_API_KEY"),
     base_url="https://api.groq.com/openai/v1"
)

def assign_tasks(goal:str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role":"system",
                "content":"""
                You are a startup COO.

                Assign ownership for tasks.

                Return ONLY JSON.

                {
                    "assignments":[
                        {
                            "task":"...",
                            "owner":"..."
                        }
                    ]
                }
                """
            },
            {
                "role":"user",
                "content":goal
            }
        ]
    )

    return json.loads(
        response.choices[0].message.content
    )

