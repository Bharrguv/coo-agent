from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url = "https://api.groq.com/openai/v1"
)

def generate_completion(messages):
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        temperature = 0,
        messages = messages
    )


    return response.choices[0].message.content