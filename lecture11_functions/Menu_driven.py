def add(a,b):
    print("Addition = ",a + b)

def sub(a,b):
    print("Subtraction =", a-b)

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        add(a,b)
    elif ch == 2:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        sub(a,b)
    
    elif ch == 3:
        break
    else:
        print("Invalid choice")