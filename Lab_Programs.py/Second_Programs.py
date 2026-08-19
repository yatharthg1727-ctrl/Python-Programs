# Lab-2 Program 2
# Simple Calculator

num1 = float(input("Enter First Number: "))
num2 = float(input("Enter Second Number: "))

print("\nResults")
print("Addition =", num1 + num2)
print("Subtraction =", num1 - num2)
print("Multiplication =", num1 * num2)

if num2 != 0:
    print("Division =", num1 / num2)
    print("Modulus =", num1 % num2)
    print("Floor Division =", num1 // num2)
else:
    print("Division, Modulus and Floor Division are not possible because second number is 0.")

print("Exponentiation =", num1 ** num2)