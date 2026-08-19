# ATM Withdrawal Program

balance = 10000
correct_pin = 1234

pin = int(input("Enter PIN: "))

if pin == correct_pin:
    amount = float(input("Enter withdrawal amount: "))

    if amount <= balance:
        balance = balance - amount
        print("Withdrawal Successful")
        print("Withdrawn Amount:", amount)
        print("Remaining Balance:", balance)
    else:
        print("Insufficient Balance")
else:
    print("Incorrect PIN")