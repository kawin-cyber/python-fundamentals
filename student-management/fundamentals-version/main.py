students = []   # list of dictionaries
#  FUNCTIONS
def add_student():
    print("\n--- Add Student ---")
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")    
    marks = []
    for i in range(3):
        m = int(input(f"Enter marks for subject {i+1}: "))
        marks.append(m)
    # Tuple (immutable subject names)
    subjects = ("Math", "Science", "English")
    
    # Dictionary for student
    student = {
        "roll": roll,
        "name": name,
        "marks": marks,
        "subjects": subjects
    }
    
    students.append(student)
    print("Student added successfully!\n")
def display_students():
    print("\n--- Student Records ---")
    if len(students) == 0:
        print("No records found.")
        return
    for s in students:
        print(f"\nRoll: {s['roll']}")
        print(f"Name: {s['name']}")
        print(f"Marks: {s['marks']}")
        print(f"Subjects: {s['subjects']}")

#OPERATORS + FUNCTIONS 
def calculate_average(marks):
    total = 0
    # Looping
    for m in marks:
        total += m
    
    avg = total / len(marks)   # arithmetic operator
    return avg
#DECISION MAKING
def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "Fail"
def show_results():
    print("\n--- Results ---")
    
    for s in students:
        avg = calculate_average(s["marks"])
        grade = assign_grade(avg)
        print(f"{s['name']} -> Average: {avg:.2f}, Grade: {grade}")

#STRINGS 
def search_student():
    name = input("\nEnter name to search: ").lower()
    found = False
    for s in students:
        # string comparison
        if s["name"].lower() == name:
            print("Student Found:", s)
            found = True
    if not found:
        print("Student not found.")
# SET 
def unique_names():
    name_set = set()
    for s in students:
        name_set.add(s["name"])
    
    print("Unique Student Names:", name_set)

# RECURSION
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

def recursion_demo():
    num = int(input("\nEnter number for factorial: "))
    print("Factorial:", factorial(num))

while True:
        print("\n===== MENU =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Show Results")
        print("4. Search Student")
        print("5. Show Unique Names")
        print("6. Recursion Demo (Factorial)")
        print("7. Exit")
        choice = input("Enter choice: ")
    
        # Decision making
        if choice == '1':
            add_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            show_results()
        elif choice == '4':
            search_student()
        elif choice == '5':
            unique_names()
        elif choice == '6':
            recursion_demo()
        elif choice == '7':
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")
