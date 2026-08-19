# search an element in a list using break.

numbers = [10,20,44,55,65]
search = int(input("Enter the element to search : "))

for num in numbers:

    if num== search:
        print("Element found")
        break
    else:
        print("Element not found")