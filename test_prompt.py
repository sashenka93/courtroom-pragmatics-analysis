from src.analyzer import analyze_question
import json

results = []

questions = [
    "Are you sure?",
    "Do you remember what happened?",
    "You don't recall the meeting, do you?",
    "Was the light red or green?",
    "How did you know the money was missing?"
]

for question in questions:

    analysis = analyze_question(question)

    results.append({
        "question": question,
        "analysis": analysis
    })

with open(
    "results.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(results, file, indent=4)

print("Saved to results.json")