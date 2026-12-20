"""
Session 1: Python Essentials - Files, APIs and JSON
Student: Anvesh
Run: python session1_student_records.py
"""
import csv
import json
from pathlib import Path
import requests

DATA_DIR = Path(__file__).parent
CSV_FILE = DATA_DIR / "students.csv"
SAMPLE_JSON_FILE = DATA_DIR / "supplementary.json"
OUTPUT_FILE = DATA_DIR / "combined_results.json"


def calculate_grade(total):
    if total >= 270:
        return "A"
    elif total >= 240:
        return "B"
    elif total >= 210:
        return "C"
    else:
        return "D"


def read_student_records():
    students = []
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            marks = [int(row["python"]), int(row["maths"]), int(row["english"])]
            total = sum(marks)
            students.append({
                "name": row["name"],
                "marks": marks,
                "total": total,
                "grade": calculate_grade(total)
            })
    return students


def read_supplementary_data(api_url=None):
    if api_url:
        try:
            response = requests.get(api_url, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.RequestException:
            pass

    with SAMPLE_JSON_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def main():
    students = read_student_records()
    extra_data = read_supplementary_data()

    result = {
        "prepared_by": "Anvesh",
        "students": students,
        "supplementary_data": extra_data
    }

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("STUDENT MARKS REPORT - ANVESH")
    print("-" * 38)
    for student in students:
        print(f'{student["name"]:<10} Total: {student["total"]:<3} Grade: {student["grade"]}')
    print("-" * 38)
    print(f"Supplementary data loaded: {extra_data['college']}")
    print(f"Saved combined JSON file: {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()