
import json
import os

FILE_NAME = "students.json"

# Load saved student data
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        students = json.load(file)
else:
    students = []


# Save student data
def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


print("====================================")
print("   SMART CLASSROOM ATTENDANCE SYSTEM")
print("====================================")

while True:

    print("\n---------- MAIN MENU ----------")
    print("1. Add Student")
    print("2. View Students")
    print("3. Mark Attendance")
    print("4. Attendance Report")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    # ADD STUDENT
    if choice == "1":

        roll = input("Enter roll number: ")

        duplicate = False

        for student in students:
            if student["roll"] == roll:
                duplicate = True
                break

        if duplicate:
            print("Roll number already exists!")

        else:
            name = input("Enter student name: ")

            student = {
                "name": name,
                "roll": roll,
                "attendance": []
            }

            students.append(student)
            save_data()

            print("Student added successfully!")

    # VIEW STUDENTS
    elif choice == "2":

        if len(students) == 0:
            print("No students found!")

        else:
            print("\n---------- STUDENT LIST ----------")

            for student in students:
                print("Name:", student["name"])
                print("Roll Number:", student["roll"])
                print("--------------------------------")

    # MARK ATTENDANCE
    elif choice == "3":

        if len(students) == 0:
            print("Please add students first!")

        else:
            print("\n---------- MARK ATTENDANCE ----------")

            for student in students:

                print("\nName:", student["name"])
                print("Roll Number:", student["roll"])

                while True:
                    status = input("Enter P for Present or A for Absent: ")

                    if status.upper() == "P":
                        student["attendance"].append("Present")
                        print("Marked Present")
                        break

                    elif status.upper() == "A":
                        student["attendance"].append("Absent")
                        print("Marked Absent")
                        break

                    else:
                        print("Invalid input! Enter P or A.")

            save_data()

    # ATTENDANCE REPORT
    elif choice == "4":

        if len(students) == 0:
            print("No student records found!")

        else:
            print("\n---------- ATTENDANCE REPORT ----------")

            for student in students:

                total = len(student["attendance"])
                present = student["attendance"].count("Present")
                absent = student["attendance"].count("Absent")

                if total > 0:
                    percentage = (present / total) * 100
                else:
                    percentage = 0

                print("\nName:", student["name"])
                print("Roll Number:", student["roll"])
                print("Total Classes:", total)
                print("Present:", present)
                print("Absent:", absent)
                print("Attendance:", round(percentage, 2), "%")
                print("--------------------------------")
    # SEARCH STUDENT
    elif choice == "6":

        if len(students) == 0:
            print("No students found!")

        else:
            search_roll = input("Enter roll number to search: ")

            found = False

            for student in students:
                if student["roll"] == search_roll:
                    print("\nStudent Found!")
                    print("Name:", student["name"])
                    print("Roll Number:", student["roll"])
                    found = True
                    break

            if not found:
                print("Student not found!")
    # EXIT
    elif choice == "5":
        print("6. Search Student")

        print("Thank you for using Smart Classroom Attendance System!")
        break

    else:
        print("Invalid choice! Please try again.")
