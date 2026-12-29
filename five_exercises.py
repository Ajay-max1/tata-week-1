# Tata Imagination — Week 1 conditional and loop exercises
# Run: python five_exercises.py

# 1. Even or odd
num = int(input("1) Enter a whole number: "))
print("Even" if num % 2 == 0 else "Odd")

# 2. Positive, negative, or zero
num = float(input("2) Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 3. Largest of three numbers
a = float(input("3) Enter first number: "))
b = float(input("   Enter second number: "))
c = float(input("   Enter third number: "))
largest = max(a, b, c)
print("Largest:", largest)

# 4. Multiplication table
num = int(input("4) Enter a number for its table: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 5. Sum from 1 to n
n = int(input("5) Enter a positive whole number: "))
if n < 1:
    print("Please enter a positive number.")
else:
    total = 0
    for value in range(1, n + 1):
        total += value
    print("Sum:", total)
