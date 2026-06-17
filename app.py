def add_student():
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    marks = input("Enter Marks: ")

    with open("students.txt", "a") as file:
        file.write(f"{roll},{name},{marks}\n")

    print("Student added successfully.")


def view_students():
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()

        if not records:
            print("No records found.")
            return

        print("\nStudent Records")
        print("-" * 30)

        for record in records:
            roll, name, marks = record.strip().split(",")
            print(f"Roll No: {roll} | Name: {name} | Marks: {marks}")

    except FileNotFoundError:
        print("No records found.")


def search_student():
    roll_no = input("Enter Roll Number to Search: ")

    try:
        with open("students.txt", "r") as file:
            records = file.readlines()

        found = False

        for record in records:
            roll, name, marks = record.strip().split(",")

            if roll == roll_no:
                print("\nStudent Found")
                print(f"Roll No: {roll}")
                print(f"Name: {name}")
                print(f"Marks: {marks}")
                found = True
                break

        if not found:
            print("Student not found.")

    except FileNotFoundError:
        print("No records found.")


def average_marks():
    try:
        with open("students.txt", "r") as file:
            records = file.readlines()

        total = 0

        for record in records:
            _, _, marks = record.strip().split(",")
            total += int(marks)

        average = total / len(records)
        print(f"Average Marks: {average:.2f}")

    except FileNotFoundError:
        print("No records found.")


while True:
    print("\nStudent Record Manager")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Average Marks")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        average_marks()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice.")
