from openai import OpenAI
import os

client = OpenAI(
    api_key = os.getenv("GROQ_API_KEY"),
    base_url = "https://api.groq.com/openai/v1"
)

def generate_projects(goal: str):

    response = client.chat.completions.create(
         model="llama-3.3-70b-versatile",
         temperature=0,
    
    messages=[
         {
                "role":"system",
                "content":"""
                You are a startup planning expert.

                Return ONLY JSON.

                {
                  "projects":[]
                }
                """
            },
            {
                "role":"user",
                "content":goal
            }
    ]
    )

    return response.choices[0].message.content

