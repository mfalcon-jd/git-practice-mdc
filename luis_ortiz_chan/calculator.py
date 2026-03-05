#!/usr/bin/env python3
"""
Simple calculator script that performs arithmetic operations on two numbers.
Supports: sum, subtraction, multiplication, and division.
"""


def get_number(prompt):
    """Get a valid number from user input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def get_operation():
    """Get a valid operation choice from user."""
    operations = {
        "1": ("+", lambda a, b: a + b, "Sum"),
        "2": ("-", lambda a, b: a - b, "Subtraction"),
        "3": ("*", lambda a, b: a * b, "Multiplication"),
        "4": ("/", lambda a, b: a / b if b != 0 else None, "Division"),
    }
    
    while True:
        print("\nChoose an operation:")
        print("1. Sum (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice in operations:
            return operations[choice]
        print("Invalid choice. Please enter 1, 2, 3, or 4.")


def main():
    """Main calculator function."""
    print("=" * 40)
    print("       SIMPLE CALCULATOR")
    print("=" * 40)
    
    # Get numbers from user
    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")
    
    # Get operation from user
    symbol, operation, operation_name = get_operation()
    
    # Perform calculation
    try:
        if operation_name == "Division" and num2 == 0:
            print(f"\nError: Cannot divide by zero!")
            return
        
        result = operation(num1, num2)
        print(f"\n{operation_name} Result:")
        print(f"{num1} {symbol} {num2} = {result}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
