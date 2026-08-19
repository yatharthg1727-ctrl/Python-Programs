# Electricity bill category calculator.

units = int(input("Enter electricity units: "))

if units <= 100:
    print("Low Consumption")
elif units <= 300:
    print("Medium Consumption")
else:
    print("High Consumption")