
import sys

current_gender = None
total_grade = 0
count = 0

for line in sys.stdin:

    line = line.strip()

    if not line:
        continue

    try:
        gender, grade = line.split("\t", 1)
        grade = float(grade)

    except ValueError:
        continue

    if current_gender == gender:
        total_grade += grade
        count += 1

    else:
        if current_gender is not None and count > 0:
            average = total_grade / count
            print(current_gender + "\t" + str(round(average, 2)))

        current_gender = gender
        total_grade = grade
        count = 1

if current_gender is not None and count > 0:
    average = total_grade / count
    print(current_gender + "\t" + str(round(average, 2)))
