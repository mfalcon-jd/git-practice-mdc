print("Simple Calculator")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Choose operation:")
print("plus")
print("subtraction")
print("times")
print("divided by")

operation = input("Operation: ").lower()

if operation == "plus":
    result = num1 + num2
elif operation == "subtraction":
    result = num1 - num2
elif operation == "times":
    result = num1 * num2
elif operation == "divided by":
    result = num1 / num2
else:
    print("Invalid operation")
    exit()

print("Result:", result)