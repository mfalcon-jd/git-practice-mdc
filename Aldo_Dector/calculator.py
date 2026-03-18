def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def main():
    print("Simple Calculator")
    print("-----------------")

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("\nEnter your choice (1/2/3/4): ").strip()

    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
    }

    if choice not in operations:
        print("Invalid choice. Please select 1, 2, 3, or 4.")
        return

    symbol, operation = operations[choice]

    try:
        result = operation(num1, num2)
        print(f"\nResult: {num1} {symbol} {num2} = {result}")
    except ValueError as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
