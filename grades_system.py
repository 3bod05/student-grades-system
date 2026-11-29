# 1210 PROG | Advanced Programming | Mini Project
# Student Grades Management System

# Module-level data structures
students = {
    101: ["Ahmed", [75, 85, 90]],
    102: ["Ali", [60, 70, 80]],
    103: ["Omar", [90, 95, 85]],
}

EXAMS = ("Exam 1", "Exam 2", "Final Exam")


# Task 10: Recursive calculation
def recursive_sum(marks):
    """Calculate the sum of a list of marks recursively without loops or sum()."""
    if not marks:
        return 0
    return marks[0] + recursive_sum(marks[1:])


# Task 5: Calculate average and grade
def calculate_average(marks):
    """Return the average of the given marks using recursive_sum()."""
    if not marks:
        return 0.0
    return recursive_sum(marks) / len(marks)


def calculate_grade(average):
    """Return the letter grade corresponding to the numerical average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Task 6: Determine passing status
def check_pass(average, passing_mark=60):
    """Return True if average meets or exceeds passing_mark, otherwise False."""
    return average >= passing_mark


# Task 1: Add a student
def add_student(students):
    """Read and validate a new student record, then add it to the dictionary."""
    try:
        student_id = int(input("Enter student ID: ").strip())
    except ValueError:
        print("Invalid ID. Please enter an integer.")
        return

    if student_id in students:
        print("Student ID already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    formatted_name = name.title()

    marks = []
    for i in range(3):
        try:
            mark = float(input(f"Enter mark for {EXAMS[i]} (0-100): ").strip())
        except ValueError:
            print("Invalid input. Mark must be a number.")
            return

        if mark < 0 or mark > 100:
            print("Invalid mark. Must be between 0 and 100.")
            return

        marks.append(int(mark) if mark.is_integer() else mark)

    students[student_id] = [formatted_name, marks]
    print("Student added successfully.")


# Task 2: Display all students
def display_students(students):
    """Traverse the students dictionary and display all records."""
    if not students:
        print("No students found.")
        return

    print("\nID\t| Name\t\t| Marks")
    print("-" * 40)
    for student_id, record in students.items():
        name, marks = record
        print(f"{student_id}\t| {name:<12}\t| {marks}")


# Task 3: Search for a student
def search_student(students, name):
    """Search for students by name (case-insensitive) and display matches."""
    query = name.strip().lower()
    found = False

    for student_id, record in students.items():
        student_name, marks = record
        if student_name.lower() == query:
            print(f"ID: {student_id} | Name: {student_name} | Marks: {marks}")
            found = True

    if not found:
        print("Student not found")


# Task 4: Update student marks
def update_marks(students, student_id):
    """Update a specific exam mark (1-3) for an existing student."""
    if student_id not in students:
        print("Student ID not found.")
        return

    try:
        exam_num = int(input("Enter exam number (1-3): ").strip())
    except ValueError:
        print("Invalid exam number.")
        return

    if exam_num not in (1, 2, 3):
        print("Invalid exam number. Choose 1, 2, or 3.")
        return

    try:
        new_mark = float(input("Enter new mark (0-100): ").strip())
    except ValueError:
        print("Invalid mark. Must be a number.")
        return

    if new_mark < 0 or new_mark > 100:
        print("Invalid mark. Must be between 0 and 100.")
        return

    students[student_id][1][exam_num - 1] = (
        int(new_mark) if new_mark.is_integer() else new_mark
    )
    print("Marks updated successfully.")


# Task 7: Display a student report
def student_report(students, student_id):
    """Display a detailed grade report for a specific student."""
    if student_id not in students:
        print("Student ID not found.")
        return

    name, marks = students[student_id]
    avg = calculate_average(marks)
    grade = calculate_grade(avg)
    status = "Pass" if check_pass(avg) else "Fail"

    print("\nSTUDENT REPORT =====")
    print(f"Student ID: {student_id}")
    print(f"Name: {name}")
    for exam_name, mark in zip(EXAMS, marks):
        print(f"{exam_name}: {mark}")
    print(f"Average: {avg:.2f}")
    print(f"Grade: {grade}")
    print(f"Status: {status}")


# Task 8: Calculate class statistics
def class_statistics(students):
    """Compute and display class-wide statistics using a 2-D marks list."""
    print("\n== CLASS STATISTICS")
    if not students:
        print("Number of students: 0")
        print("Exam 1 average: 0.00")
        print("Exam 2 average: 0.00")
        print("Final Exam average: 0.00")
        print("Highest student average: 0.00")
        print("Lowest student average: 0.00")
        print("Passed students: 0")
        print("Failed students: 0")
        print("Pass percentage: 0.00%")
        return

    # Build 2-D list of marks using list comprehension
    marks_2d = [record[1] for record in students.values()]
    num_students = len(marks_2d)
    num_exams = len(EXAMS)

    # Calculate each exam average using nested loops
    exam_averages = []
    for col in range(num_exams):
        col_sum = 0
        for row in range(num_students):
            col_sum += marks_2d[row][col]
        exam_averages.append(col_sum / num_students)

    student_averages = [calculate_average(row) for row in marks_2d]
    highest_avg = max(student_averages)
    lowest_avg = min(student_averages)

    passed_students = sum(1 for avg in student_averages if check_pass(avg))
    failed_students = num_students - passed_students
    pass_percentage = (passed_students / num_students) * 100

    print(f"Number of students: {num_students}")
    for exam_name, exam_avg in zip(EXAMS, exam_averages):
        print(f"{exam_name} average: {exam_avg:.2f}")
    print(f"Highest student average: {highest_avg:.2f}")
    print(f"Lowest student average: {lowest_avg:.2f}")
    print(f"Passed students: {passed_students}")
    print(f"Failed students: {failed_students}")
    print(f"Pass percentage: {pass_percentage:.2f}%")


# Task 9: Display unique grades
def display_unique_grades(students):
    """Collect unique letter grades into a set and display them with their count."""
    unique_grades = set()
    for record in students.values():
        avg = calculate_average(record[1])
        unique_grades.add(calculate_grade(avg))

    print(f"Unique grades: {unique_grades}")
    print(f"Number of unique grades: {len(unique_grades)}")


def display_menu():
    """Display the main menu options."""
    print("\n===== STUDENT GRADES SYSTEM =====")
    print("1. Add a student")
    print("2. Display all students")
    print("3. Search for a student")
    print("4. Update student marks")
    print("5. Display student report")
    print("6. Display class statistics")
    print("7. Display unique grades")
    print("8. Exit")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            name = input("Enter student name: ")
            search_student(students, name)
        elif choice == "4":
            try:
                student_id = int(input("Enter student ID: ").strip())
                update_marks(students, student_id)
            except ValueError:
                print("Invalid ID. Please enter an integer.")
        elif choice == "5":
            try:
                student_id = int(input("Enter student ID: ").strip())
                student_report(students, student_id)
            except ValueError:
                print("Invalid ID. Please enter an integer.")
        elif choice == "6":
            class_statistics(students)
        elif choice == "7":
            display_unique_grades(students)
        elif choice == "8":
            print("Goodbye")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()