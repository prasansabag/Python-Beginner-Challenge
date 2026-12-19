
# Write and read a file
with open("sample.txt","w") as file:
    file.write("Hello! I am learning Python.")

with open("sample.txt","r") as file:
    print(file.read())


# Save student name and marks
name=input("Enter student name: ")
marks=input("Enter marks: ")

with open("students.txt","a") as file:
    file.write(name+","+marks+"\n")

# Display saved data
try:
    with open("students.txt","r") as file:
        data=file.read()

        if data:
            print(data)
        else:
            print("file is empty.")

except FileNotFoundError:
    print("student data file does not exist.")


# Handle invalid numeric input
try:
    number = float(input("enter a number: "))
    print("number:", number)

except ValueError:
    print("invalid input! please enter a numeric value.")
