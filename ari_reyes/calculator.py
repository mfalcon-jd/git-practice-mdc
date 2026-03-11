def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")

def get_operation():
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    while True:
        choice = input("Enter 1, 2, 3, or 4: ")
        if choice in ['1', '2', '3', '4']:
            return choice
        else:
            print("Invalid choice. Please try again.")

num1 = get_number("Enter the first number: ")
num2 = get_number("Enter the second number: ")
operation = get_operation()

if operation == '1':
    result = num1 + num2
    op_symbol = '+'
elif operation == '2':
    result = num1 - num2
    op_symbol = '-'
elif operation == '3':
    result = num1 * num2
    op_symbol = '*'
elif operation == '4':
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
        exit()
    result = num1 / num2
    op_symbol = '/'

print(f"{num1} {op_symbol} {num2} = {result}")
