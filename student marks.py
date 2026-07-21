def calculate_grades(percentage):
    """Assigns a letter grade based on the percentage."""
    if percentage >= 90:
        return 'A'
    elif percentage >= 80:
        return 'B'
    elif percentage >= 70:
        return 'C'
    elif percentage >= 60:
        return 'D'
    else:
        return 'F'

def main():
    print("=" * 35)
    print(" STUDENT MARK LIST ANALYZER")
    print("=" * 35)

    # 1. Get Student Info
    name = input("Enter student name: ")
    try:
        num_subjects = int(input("Enter number of subjects: "))
    except ValueError:
        print("Invalid number of subjects. Exiting...")
        return

    marks = []
    total_marks = 0

    # 2. Collect Marks for each subject
    print("\n--- Enter Marks ---")
    for i in range(num_subjects):
        while True:
            try:
                subject_mark = float(input(f"Enter marks for Subject {i+1}: "))
                if 0 <= subject_mark <= 100:
                    marks.append(subject_mark)
                    total_marks += subject_mark
                    break
                else:
                    print("Please enter a valid mark between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter numbers only.")

    # 3. Calculations
    average = total_marks / num_subjects
    percentage = average  # Assuming total max marks per subject is 100
    grade = calculate_grades(percentage)

    # 4. Display the Report
    print("\n" + "=" * 35)
    print("          STUDENT REPORT          ")
    print("=" * 35)
    print(f"Student Name : {name}")
    print("-" * 35)
    for i, mark in enumerate(marks, 1):
        print(f"Subject {i}   : {mark:.2f}")
    print("-" * 35)
    print(f"Total Marks  : {total_marks:.2f}")
    print(f"Average      : {average:.2f}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")
    print("=" * 35)

if __name__ == "__main__":
    main()
