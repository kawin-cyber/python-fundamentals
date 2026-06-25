import os

FILE_NAME = "students.txt"

# ------------------ ADD STUDENT ------------------
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{roll},{name},{marks}\n")

    print("✅ Student record added successfully!")


# ------------------ VIEW STUDENTS ------------------
def view_students():
    if not os.path.exists(FILE_NAME):
        print("⚠ No records found!")
        return

    with open(FILE_NAME, "r") as f:
        data = f.readlines()

    if not data:
        print("⚠ File is empty!")
        return

    print("\n--- Student Records ---")
    for line in data:
        roll, name, marks = line.strip().split(",")
        print(f"Roll: {roll} | Name: {name} | Marks: {marks}")


# ------------------ SEARCH STUDENT ------------------
def search_student():
    roll_search = input("Enter Roll Number to search: ")

    found = False
    with open(FILE_NAME, "r") as f:
        for line in f:
            roll, name, marks = line.strip().split(",")
            if roll == roll_search:
                print(f"Found -> Name: {name}, Marks: {marks}")
                found = True
                break

    if not found:
        print("❌ Student not found!")


# ------------------ UPDATE STUDENT ------------------
def update_student():
    roll_update = input("Enter Roll Number to update: ")
    updated = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            roll, name, marks = line.strip().split(",")
            if roll == roll_update:
                name = input("Enter new name: ")
                marks = input("Enter new marks: ")
                f.write(f"{roll},{name},{marks}\n")
                updated = True
            else:
                f.write(line)

    if updated:
        print("✅ Record updated successfully!")
    else:
        print("❌ Student not found!")


# ------------------ DELETE STUDENT ------------------
def delete_student():
    roll_delete = input("Enter Roll Number to delete: ")
    deleted = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            roll, name, marks = line.strip().split(",")
            if roll != roll_delete:
                f.write(line)
            else:
                deleted = True

    if deleted:
        print("🗑 Record deleted successfully!")
    else:
        print("❌ Student not found!")


# ------------------ MAIN MENU ------------------
def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("⚠ Invalid choice! Try again.")


# ------------------ RUN PROGRAM ------------------
main()
