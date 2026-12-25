
# THE SATYENDRA SCHOOL
# Student Learning Management System

students = []

def add_student():
    print("\n--- Student Registration ---")

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter course name: ")

    student = {
        "Name": name,
        "Age": age,
        "Course": course,
        "Progress": "Not Started"
    }

    students.append(student)

    print("\nStudent registered successfully!")


def view_students():
    print("\n--- Registered Students ---")

    if not students:
        print("No students registered yet.")
        return

    for number, student in enumerate(students, start=1):
        print(f"\nStudent {number}")
        print("Name:", student["Name"])
        print("Age:", student["Age"])
        print("Course:", student["Course"])
        print("Progress:", student["Progress"])


def update_progress():
    name = input("\nEnter student name: ")

    for student in students:
        if student["Name"].lower() == name.lower():

            print("\n1. Not Started")
            print("2. In Progress")
            print("3. Completed")

            choice = input("Select progress: ")

            progress_options = {
                "1": "Not Started",
                "2": "In Progress",
                "3": "Completed"
            }

            if choice in progress_options:
                student["Progress"] = progress_options[choice]
                print("Progress updated successfully!")
            else:
                print("Invalid choice!")

            return

    print("Student not found!")


def main():

    while True:
        print("\n================================")
        print("      THE SATYENDRA SCHOOL")
        print("   Student Learning Management")
        print("================================")

        print("1. Register Student")
        print("2. View All Students")
        print("3. Update Learning Progress")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            update_progress()

        elif choice == "4":
            print("\nThank you for using The Satyendra School!")
            break

        else:
            print("Invalid choice! Try again.")


main()
