
# Even or odd
num=int(input("enter a number: "))

if num%2==0:
    print("even number")
else:
    print("odd number")

# Grade calculator
marks=float(input("\nenter marks: "))

if marks>=90:
    print("grade A")
elif marks>=80:
    print("grade B")
elif marks>=70:
    print("grade C")
elif marks>=60:
    print("grade D")
else:
    print("grade F")

# Leap year
year=int(input("\nenter a year: "))

if (year%400==0) or (year%4==0 and year%100!=0):
    print("leap year")
else:
    print("not a leap year")

# Simple calculator
a = float(input("\nenter first number: "))
b = float(input("enter second number: "))

operator = input("enter operator (+, -, *, /): ")

if operator=="+":
    print(a+b)
elif operator=="-":
    print(a-b)
elif operator=="*":
    print(a*b)
elif operator=="/":
    if b!=0:
        print(a/b)
    else:
        print("cannot divide by zero")
else:
    print("invalid operator")
