#!/usr/bin/env python3
"""
Simple CLI Calculator
- Captures two numbers
- Lets you choose an operation: +, -, *, /
- Handles invalid inputs and division by zero
"""

def get_number(prompt: str) -> float:
    """Prompt the user until they enter a valid number."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("❌ Invalid number. Please try again (e.g., 10, 3.14, -2).")

def get_operation() -> str:
    """Prompt the user to choose a valid arithmetic operation."""
    valid_ops = {"+": "addition", "-": "subtraction", "*": "multiplication", "/": "division"}
    while True:
        op = input("Choose operation (+, -, *, /): ").strip()
        if op in valid_ops:
            return op
        print("❌ Invalid operation. Please choose one of: +  -  *  /")

def calculate(a: float, b: float, op: str) -> float:
    """Perform the arithmetic operation."""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.")
        return a / b
    else:
        raise ValueError(f"Unsupported operation: {op}")

def main():
    print("=== Simple Calculator ===")
    while True:
        # Capture inputs
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        op = get_operation()

        # Compute
        try:
            result = calculate(num1, num2, op)
            print(f"✅ Result: {num1} {op} {num2} = {result}")
        except ZeroDivisionError as zde:
            print(f"❌ Error: {zde}")

        # Continue?
        again = input("Do you want to perform another calculation? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye! 👋")
            break

if __name__ == "__main__":
    main()