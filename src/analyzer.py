from src.claude_client import client
from config.settings import MODEL
import json


def analyze_question(question):

    with open(
        "prompts/forensic_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:
        template = file.read()

    prompt = template.replace(
        "{question}",
        question
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=300,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    response_text = response.content[0].text

    return json.loads(response_text)