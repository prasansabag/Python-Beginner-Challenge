
# Different data types
integer=10
decimal=5.5
text="Python"
boolean=True

print(type(integer))
print(type(decimal))
print(type(text))
print(type(boolean))

# Celsius to Fahrenheit
celsius=float(input("enter temperature in celsius: "))
fahrenheit=(celsius * 9/5)+32
print("temperature in fahrenheit:", fahrenheit)

# Area and perimeter of rectangle
length=float(input("enter length: "))
breadth=float(input("enter breadth: "))

area=length*breadth
perimeter=2*(length+breadth)

print("area:", area)
print("perimeter:", perimeter)

# Comparison operators
x=10
y=20

print(x>y)
print(x<y)
print(x==y)
print(x!=y)

# Logical operators
print(x>5 and y>10)
print(x>15 or y>10)
print(not(x>5))
