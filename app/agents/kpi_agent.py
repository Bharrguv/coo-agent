import os
import json
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def analyze_kpi(total_tasks, completed_tasks):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0,
        messages=[
            {
                "role":"system",
                "content":"""
                You are a startup COO.

                Return ONLY JSON.

                {
                  "completion_rate":"",
                  "status":"",
                  "recommendation":""
                }
                """
            },
            {
                "role":"user",
                "content":f"""
                Total Tasks: {total_tasks}
                Completed Tasks: {completed_tasks}
                """
            }
        ]
    )

    return json.loads(
        response.choices[0].message.content
    )