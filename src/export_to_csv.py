import csv


def export_to_csv(results, output_file):

    if not results:
        return

    fieldnames = [
        "original_question",
        "translated_question",
        "question_type",
        "presupposition_present",
        "presupposition_type",
        "presupposed_content",
        "coercion_score",
        "pragmatic_strategy",
        "confidence",
        "linguistic_justification"
    ]

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for row in results:
            writer.writerow(row)