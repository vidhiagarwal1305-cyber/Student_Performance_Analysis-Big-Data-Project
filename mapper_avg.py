
import csv
import sys

with open("student_performance.csv", "r") as f:

    reader = csv.DictReader(f)

    for row in reader:

        try:
            gender = row["Gender"].strip()
            grade = float(row["FinalGrade"])

            if gender:
                print(gender + "\t" + str(grade))

        except (ValueError, KeyError, TypeError):
            print("Invalid student data", file=sys.stderr)
