print("The login system")
print("You have only 3 attempts to login")

username = "yatharth"
password = "9876"

for attempt in range(3):
    u = input("enter username:")
    p = input("enter password:")
    if u == username and p== password:

        print("login successful")
        break
    else:
        print("wrong username or password")
else:
    print("Account Locked")