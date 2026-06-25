
# Student Records Management using Text File

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")

    with open("students.txt", "a") as f:
        f.write(f"{roll},{name},{course},{marks}\n")
    print("Student record added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as f:
            print("\n--- Student Records ---")
            for line in f:
                roll, name, course, marks = line.strip().split(",")
                print(f"Roll: {roll}, Name: {name}, Course: {course}, Marks: {marks}")
    except FileNotFoundError:
        print("No records found. Please add students first.\n")


def search_student():
    roll = input("Enter Roll Number to search: ")
    found = False
    try:
        with open("students.txt", "r") as f:
            for line in f:
                r, name, course, marks = line.strip().split(",")
                if r == roll:
                    print(f"Record Found → Roll: {r}, Name: {name}, Course: {course}, Marks: {marks}")
                    found = True
                    break
        if not found:
            print("No student found with that roll number.\n")
    except FileNotFoundError:
        print("No records found.\n")


def delete_student():
    roll = input("Enter Roll Number to delete: ")
    records = []
    found = False
    try:
        with open("students.txt", "r") as f:
            records = f.readlines()

        with open("students.txt", "w") as f:
            for line in records:
                r, name, course, marks = line.strip().split(",")
                if r != roll:
                    f.write(line)
                else:
                    found = True

        if found:
            print("Record deleted successfully!\n")
        else:
            print("No student found with that roll number.\n")
    except FileNotFoundError:
        print("No records found.\n")


while True:
        print("\n--- Student Records Menu ---")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")
