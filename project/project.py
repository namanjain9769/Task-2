
import json
import os

FILE_NAME = "students.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data
            return []

    except (json.JSONDecodeError, OSError):
        print("File is empty or cannot be read.")
        return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    name = input("Enter student name: ")
    roll_number = input("Enter roll number: ")

    for student in students:
        if student["roll_number"] == roll_number:
            print("Roll number already exists.")
            return

    marks = []

    try:
        n = int(input("Enter number of subjects: "))

        if n <= 0:
            print("Number of subjects must be positive.")
            return

        for i in range(n):
            mark = float(input(f"Enter marks for subject {i + 1}: "))

            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                return

            marks.append(mark)

    except ValueError:
        print("Invalid input. Please enter numbers.")
        return

    student = {
        "name": name,
        "roll_number": roll_number,
        "marks": marks
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n----- STUDENT RECORDS -----")

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll_number"])
        print("Marks:", student["marks"])

        if student["marks"]:
            print("Average:", sum(student["marks"]) / len(student["marks"]))

        print("---------------------------")


def search_student(students):
    roll_number = input("Enter roll number to search: ")

    for student in students:
        if student["roll_number"] == roll_number:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_number"])
            print("Marks:", student["marks"])

            if student["marks"]:
                print("Average:", sum(student["marks"]) / len(student["marks"]))

            return

    print("Student not found.")


def calculate_average(students):
    roll_number = input("Enter roll number: ")

    for student in students:
        if student["roll_number"] == roll_number:
            marks = student["marks"]

            if not marks:
                print("No marks available.")
                return

            average = sum(marks) / len(marks)
            print("Student:", student["name"])
            print("Average Marks:", average)
            return

    print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll Number")
        print("4. Calculate Average Marks")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            calculate_average(students)

        elif choice == "5":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
