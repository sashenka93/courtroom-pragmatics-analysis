import re


def extract_questions(text):

    questions = []

    pattern = r'MR\.\s+[A-Z]+:\s*(.+?\?)'

    matches = re.findall(
        pattern,
        text,
        re.MULTILINE
    )

    for match in matches:
        questions.append(match.strip())

    return questions