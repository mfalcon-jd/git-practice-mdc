num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("1. +")
print("2. -")
print("3. *")
print("4. /")

op = input("Enter option (1/2/3/4): ")

if op == "1":
    result = num1 + num2
elif op == "2":
    result = num1 - num2
elif op == "3":
    result = num1 * num2
elif op == "4":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: cannot divide by zero"
else:
    result = "Invalid option"

print("Result:", result)