import csv
from pathlib import Path
from utils import calculate_average, calculate_grade

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "students.csv"


def load_students_data(file_path):
    """
    Load student data from CSV file.
    Returns a list of dictionaries.
    """
    students = []

    try:
        with open(file_path, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "name": row["name"],
                    "scores": [
                        int(row["math"]),
                        int(row["physics"]),
                        int(row["cs"])
                    ]
                })
    except FileNotFoundError:
        print("❌ Data file not found.")
    except ValueError:
        print("❌ Invalid data format detected.")

    return students


def analyze_students(students):
    """
    Analyze student performance and print results.
    """
    print("\n📊 Student Performance Report\n")

    topper = None
    lowest = None

    for student in students:
        avg = calculate_average(student["scores"])
        grade = calculate_grade(avg)

        student["average"] = avg
        student["grade"] = grade

        print(f"Name: {student['name']}")
        print(f"Average Score: {avg}")
        print(f"Grade: {grade}")
        print("-" * 30)

        if topper is None or avg > topper["average"]:
            topper = student

        if lowest is None or avg < lowest["average"]:
            lowest = student

    print("\n🏆 Top Performer:", topper["name"], f"({topper['average']})")
    print("⚠️ Needs Improvement:", lowest["name"], f"({lowest['average']})")


def main():
    students = load_students_data(DATA_FILE)

    if not students:
        print("No data to analyze.")
        return

    analyze_students(students)


if __name__ == "__main__":
    main()
