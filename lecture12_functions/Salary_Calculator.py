def salary(salary,tax=10):
    total=(salary*tax)/100

    net = salary - total

    print("Net salary",net)
s = int(input("Enter the salary:"))
salary(s)