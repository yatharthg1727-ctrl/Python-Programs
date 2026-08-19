def rectangle():
    n1 = int(input("Enter length:"))
    n2 = int(input("Enter breadth:"))
    area = n1 * n2
    print("Area of rectangle = ", area)

def square():
    s = int(input("Enter side of square:"))
    area = s*s
    print("Area of Square = ",area)

def circle():
    r = int(input("Enter radius of circle:"))
    area = 3.14 * r * r
    print("Area of Circle = ",area)

rectangle()
square()
circle()