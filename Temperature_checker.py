# Temperature category checker (hot,Warm,Cold).

temp = float(input("Enter temperature: "))

if temp >= 35:
    print("Hot")
elif temp >= 20:
    print("Warm")
else:
    print("Cold")