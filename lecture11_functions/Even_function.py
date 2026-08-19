def even(n):
    if n % 2 == 0:
        print(n, "is an even number")
    else:
        print(n, "is not an even number")

n = int(input("Enter Number:"))
even(n)