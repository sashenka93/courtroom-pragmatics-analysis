from src.claude_client import client
from config.settings import MODEL


def translate_question(question):

    with open(
        "prompts/translation_prompt.txt",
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
        max_tokens=200,
        temperature=0,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.content[0].text.strip().strip('"')
