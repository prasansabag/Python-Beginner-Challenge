
# Largest of three numbers
def largest(a,b,c):
    return max(a,b,c)

print("largest:",largest(10,25,15))


# Check prime number
def is_prime(n):
    if n<2:
        return False

    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return False

    return True

number=int(input("enter a number: "))
print("prime:",is_prime(number))


# Average of marks
def average(marks):
    return sum(marks)/len(marks) if marks else 0

print("average:",average([80, 90, 85, 75]))


# Calculator using functions
def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "cannot divide by zero"
    return a/b

a=float(input("enter first number: "))
b=float(input("enter second number: "))

print("addition:",add(a,b))
print("subtraction:",subtract(a,b))
print("multiplication:",multiply(a,b))
print("division:",divide(a,b))
