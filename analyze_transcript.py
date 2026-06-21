from src.question_extractor import extract_questions
from src.analyzer import analyze_question
from src.export_to_csv import export_to_csv

import json

with open(
    "transcripts/sample1.txt",
    "r",
    encoding="utf-8"
) as file:
    transcript = file.read()

questions = extract_questions(transcript)

results = []

for question in questions:

    print(f"Analyzing: {question}")

    analysis = analyze_question(question)

    analysis["question"] = question

    results.append(analysis)

# JSON Output
with open(
    "outputs/sample1.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(
        results,
        file,
        indent=4
    )

# CSV Output
export_to_csv(
    results,
    "outputs/sample1.csv"
)

print("Analysis complete.")