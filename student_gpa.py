# Achraf Ramu
# File: student_gpa.py
# We have to  Check each the GPA for each student for Dean's List and Honor Roll eligibility.

while True:
    last_name = input("Last name (ZZZ to quit): ").strip()
    if last_name == "ZZZ":
        break

    first_name = input("First name: ").strip()
    gpa = float(input("GPA: "))

    if gpa >= 3.5:
        print(f"{first_name} {last_name} made the Dean's List.")

    if gpa >= 3.25:
        print(f"{first_name} {last_name} made the Honor Roll.")
    else:
        print(f"{first_name} {last_name} did not qualify for either honor.")