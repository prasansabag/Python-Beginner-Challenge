


import os

FILE_NAME = "students.txt"


# Function to load student records
def load_students():
    students = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r") as file:
            for line in file:
                parts=line.strip().split("|")

                if len(parts)==3:
                    name=parts[0]
                    roll=parts[1]
                    marks=[float(x) for x in parts[2].split(",")]

                    students.append({
                        "name":name,
                        "roll":roll,
                        "marks":marks
                    })

    return students


# Function to save student records
def save_students(students):
    with open(FILE_NAME,"w") as file:
        for student in students:
            marks=",".join(map(str,student["marks"]))

            file.write(
                student["name"]+"|" +
                student["roll"]+"|" +
                marks+"\n"
            )


# Function to add a student
def add_student(students):
    name=input("enter student name: ").strip()
    roll=input("enter roll number: ").strip()

    if not name or not roll or "|" in name or "|" in roll:
        print("invalid name or roll number.")
        return

    for student in students:
        if student["roll"]==roll:
            print("roll number already exists!")
            return

    marks = []

    try:
        n=int(input("enter number of subjects: "))

        if n<=0:
            print("number of subjects must be positive.")
            return

        for i in range(n):
            mark = float(input("Enter marks: "))

            if mark<0 or mark>100:
                print("Marks must be between 0 and 100.")
                return

            marks.append(mark)

    except ValueError:
        print("Invalid input! Enter numeric values.")
        return

    students.append({
        "name":name,
        "roll":roll,
        "marks":marks
    })

    save_students(students)
    print("Student added successfully!")


# Function to view all students
def view_students(students):
    if not students:
        print("no student records found.")
        return

    for student in students:
        print("\nname:", student["name"])
        print("roll Number:", student["roll"])
        print("marks:", student["marks"])


# Function to search student
def search_student(students):
    roll=input("enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("student found!")
            print("name:",student["name"])
            print("roll Number:",student["roll"])
            print("marks:",student["marks"])
            return

    print("student not found!")


# Function to calculate average marks
def calculate_average(students):
    roll=input("enter roll number: ")

    for student in students:
        if student["roll"] == roll:
            marks=student["marks"]
            average=sum(marks)/len(marks)

            print("student:",student["name"])
            print("average marks:",average)
            return

    print("student not found!")


# Main program
students=load_students()

while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student by Roll Number")
    print("4. Calculate Average Marks")
    print("5. Exit")

    try:
        choice=int(input("enter your choice: "))

        if choice==1:
            add_student(students)

        elif choice==2:
            view_students(students)

        elif choice==3:
            search_student(students)

        elif choice==4:
            calculate_average(students)

        elif choice==5:
            print("thank you for using the system!")
            break

        else:
            print("invalid choice! Try again.")

    except ValueError:
        print("please enter a valid menu number.")


