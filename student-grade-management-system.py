print("===== Welcome to the Student Grade Management System =====")

# List of students
students = []

# Function to add a student
def add_student():
    print("\nAdd a Student")

    name = input("Name: ")
    assignment_mark = int(input("Assignment mark: "))
    exam_mark = int(input("Exam mark: "))

    final_mark = round((assignment_mark * 0.4) + (exam_mark * 0.6), 1)

    # Prints students' information
    print()
    print(f"Name: {name} ")
    print(f"Assignment mark: {assignment_mark}%")
    print(f"Exam mark: {exam_mark}%")
    print(f"Your final mark is {final_mark}%")

    # Stores the students' info in a dictionary
    student = {
        "name": name,
        "assignment_mark": assignment_mark,
        "exam_mark": exam_mark,
        "final_mark": final_mark
    }

    # Adds to the 'student' list
    students.append(student)

    if len(students) == 0:
        print("No students added yet.")
        return

# Function to view a student
def view_students():
    print("\nStudents' Details")
    # Prints each student's information
    for student in students:
        for key, value in student.items():
            print(f"{key}: {value}")
        print()

    # Check if the list is empty
    if len(students) == 0:
        print("No students added yet.")
        return

# Function to calculate class average
def calculate_class_average():
    total = 0
    # Class' total
    for student in students:
        total += student["final_mark"]

    # Class' Average
    average = round(total / len(students), 1)
    print(f"Class Average: {average}%")

    if len(students) == 0:
        print("No students added yet.")
        return

# Function to save and load
def save_results():
    with open("students.txt", "w") as file:
        for student in students:
            line = f"{student["name"]}|{student["assignment_mark"]}|{student["exam_mark"]}|{student["final_mark"]}\n"
            file.write(line)
    print("Results saved. ")

# Loads the file
def load_results():
    try:
        with open("students.txt", "r") as file:
            students.clear()

            for line in file:
                name, assignment, exam, final = line.strip().split("|")

                student = {
                    "name": name,
                    "assignment_mark": float(assignment),
                    "exam_mark": float(exam),
                    "final_mark": float(final)
                }

                students.append(student)

        print("Results loaded.")

    except FileNotFoundError:
        print("No saved results")


# Option Print Statements
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Calculate Class Average")
    print("4. Save Results")
    print("5. Load Results")
    print("6. Exit\n")

    # Option menu
    option = int(input("Pick an option: "))

    if option == 1:
        add_student()
    elif option == 2:
        view_students()
    elif option == 3:
        calculate_class_average()
    elif option == 4:
        save_results()
    elif option == 5:
        load_results()
    elif option == 6:
        print("Exiting....\n Goodbye!")
        break
    else:
        print("Not an option.")
