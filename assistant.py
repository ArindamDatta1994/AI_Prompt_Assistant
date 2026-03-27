#from groq import Groq
from openai import OpenAI
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_summary_and_actions(text: str):
    prompt = f"""
    Summarize the following text and extract action items.

    Return ONLY valid JSON in this format:
    {{
      "summary": "...",
      "action_items": ["...", "..."]
    }}

    Do NOT include any explanation.

    Text:
    {text}
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    output = response.choices[0].message.content

    try:
        return json.loads(output)
    except:
        return {"error": "Invalid JSON", "raw_output": output}