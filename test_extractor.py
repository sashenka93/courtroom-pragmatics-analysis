from src.question_extractor import extract_questions

with open(
    "transcripts/sample1.txt",
    "r",
    encoding="utf-8"
) as file:
    transcript = file.read()

questions = extract_questions(transcript)

print(questions)