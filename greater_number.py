# Find the larger of two numbers.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("Larger number is:", a)
elif b > a:
    print("Larger number is:", b)
else:
    print("Both numbers are equal.")