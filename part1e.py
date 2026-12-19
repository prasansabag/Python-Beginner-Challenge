
# List of five subjects
subjects =["maths","physics","programming","electronics","english"]

for subject in subjects:
    print(subject)

# Five marks
marks=[]

for i in range(5):
    mark=float(input("enter marks: "))
    marks.append(mark)

print("total:",sum(marks))
print("average:",sum(marks) / len(marks))
print("highest:",max(marks))
print("lowest:",min(marks))

# Student dictionary
student = {
    "name":"Prasansa",
    "roll_number":101,
    "marks":marks
}

print(student)

# Search for a name
names=["Aman","Sneha","Rahul","Priya"]
search_name=input("\nenter name to search: ")

if search_name in names:
    print("name exists")
else:
    print("name does not exist")

# Character frequency
text = input("\nenter a string: ")
frequency={}

for char in text:
    frequency[char]=frequency.get(char, 0) + 1

print("character frequency:",frequency)
