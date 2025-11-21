def get_marks(subjects):
    """
    Ask user for marks of each subject.
    Ensures input is valid (0–100).
    """
    marks = []
    for subj in subjects:
        while True:
            entry = input(f"Enter marks for {subj} (0-100): ").strip()

            if entry == "":
                print("Please enter a number.")
                continue

            # validate integer value
            try:
                m = int(entry)
            except ValueError:
                print("Invalid input. Enter only whole numbers.")
                continue

            # validate range
            if m < 0 or m > 100:
                print("Marks must be between 0 and 100.")
                continue

            marks.append(m)
            break

    return marks


def calculate_results(marks):
    total = sum(marks)
    max_total = len(marks) * 100
    percentage = (total / max_total) * 100
    return total, percentage


def get_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def main():
    print("=== Student Grade Calculator ===")

    name = input("Enter student name: ").strip()
    if name == "":
        name = "Unknown Student"

    # Subjects list (you can add/remove subjects anytime)
    subjects = ["Math", "Physics", "Chemistry", "English", "Computer"]
    print("\nWe will ask marks for:", ", ".join(subjects))

    marks = get_marks(subjects)
    total, percentage = calculate_results(marks)
    grade = get_grade(percentage)

    print("\n----- RESULT -----")
    print(f"Name       : {name}")

    for subj, m in zip(subjects, marks):
        print(f"{subj:10}: {m}")

    print(f"Total      : {total} / {len(subjects) * 100}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")
    print("------------------")


if __name__ == "__main__":
    main()