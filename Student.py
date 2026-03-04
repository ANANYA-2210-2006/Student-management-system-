students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    students.append({"name": name, "roll": roll})
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No student records found.\n")
    else:
        for student in students:
            print(f"Name: {student['name']}, Roll No: {student['roll']}")
        print()

while True:
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.\n")
