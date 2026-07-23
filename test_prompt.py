from src.analyzer import analyze_question
from src.translator import translate_question
from src.export_to_csv import export_to_csv
import json

results = []

questions = [
    "ඔබට ඒක මතකද?",
    "ඔබ එදා එම ස්ථානයේ සිටියා නේද?",
    "ඔබ පණිවිඩ මකා දැමුවේ ඇයි?",
    "ඔබේ නම කුමක්ද?"
]

for question in questions:

    translated_question = translate_question(question)

    analysis = analyze_question(
        translated_question
    )

    analysis["original_question"] = question
    analysis["translated_question"] = translated_question

    results.append(analysis)

# JSON Output
with open(
    "results.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(
        results,
        file,
        indent=4,
        ensure_ascii=False
    )

# CSV Output
export_to_csv(
    results,
    "outputs/results.csv"
)

print("Saved to CSV")
print("Saved to results.json")