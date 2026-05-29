from openai import OpenAI
import json
import re

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

LOCAL_MODEL = "llama-3.2-3b-instruct"


def extract_json(text):
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        return match.group(0)

    raise ValueError("No JSON found in model response")


def generate_next_case(previous_result):
    prompt = f"""
You are a detective game master.

Generate a new NLP mafia detective case.

Previous result:
{previous_result}

Rules:
- Create exactly 5 suspects.
- Each suspect must have exactly 2 statements.
- One suspect must be the true mafia.
- Some statements should include uncertainty, contradiction, or emotional language.
- Return ONLY valid JSON.
- Do not use markdown.

JSON format:

{{
  "crime_story": "...",
  "suspects": {{
    "Name1": ["statement 1", "statement 2"],
    "Name2": ["statement 1", "statement 2"],
    "Name3": ["statement 1", "statement 2"],
    "Name4": ["statement 1", "statement 2"],
    "Name5": ["statement 1", "statement 2"]
  }},
  "true_mafia": "Name1"
}}
"""

    response = client.chat.completions.create(
        model=LOCAL_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.8
    )

    text = response.choices[0].message.content

    json_text = extract_json(text)

    return json.loads(json_text)