
# Print numbers from 1 to 100
for i in range(1,101):
    print(i)

# Multiplication table
n=int(input("\nenter a number: "))

for i in range(1,11):
    print(n,"x",i,"=",n*i)

# Sum of numbers from 1 to N
n=int(input("\nenter N: "))
total=0

for i in range(1,n+1):
    total+=i

print("sum:",total)

# Count vowels
word = input("\nenter a word: ")
count = 0

for char in word.lower():
    if char in "aeiou":
        count += 1

print("number of vowels:", count)

# Prime numbers between 1 and 100
for num in range(2,101):
    prime=True

    for i in range(2, num):
        if num%i==0:
            prime=False
            break

    if prime:
        print(num)
