# Lab-2 Program 1
# Demonstration of all Python Operators

a = 15
b = 4

print("Arithmetic Operators")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulus:", a % b)
print("Floor Division:", a // b)
print("Exponent:", a ** b)

print("\nComparison Operators")
print("a == b :", a == b)
print("a != b :", a != b)
print("a > b :", a > b)
print("a < b :", a < b)
print("a >= b :", a >= b)
print("a <= b :", a <= b)

print("\nAssignment Operators")
x = 10
print("Initial Value:", x)

x += 5
print("+= :", x)

x -= 3
print("-= :", x)

x *= 2
print("*= :", x)

x /= 4
print("/= :", x)

x %= 3
print("%= :", x)

x **= 2
print("**= :", x)

x //= 2
print("//= :", x)

print("\nLogical Operators")
p = True
q = False

print("p and q :", p and q)
print("p or q :", p or q)
print("not p :", not p)

print("\nBitwise Operators")
print("a & b :", a & b)
print("a | b :", a | b)
print("a ^ b :", a ^ b)
print("~a :", ~a)
print("a << 2 :", a << 2)
print("a >> 2 :", a >> 2)

print("\nMembership Operators")
list1 = [10, 20, 30, 40]
print("20 in list1 :", 20 in list1)
print("50 not in list1 :", 50 not in list1)

print("\nIdentity Operators")
list2 = list1
list3 = [10, 20, 30, 40]

print("list1 is list2 :", list1 is list2)
print("list1 is list3 :", list1 is list3)
print("list1 == list3 :", list1 == list3)