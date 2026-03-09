#!/usr/bin/env python3

"""Simple terminal calculator that reads two numbers and an operation, then prints the result."""

def read_number(prompt: str) -> float:
    """
    Keep asking the user for a number until a valid float is provided.
    Using a loop avoids crashing on bad input and improves UX.
    """
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid number. Please try again (e.g., 3, -2.5, 0.75).")


def read_operation() -> str:
    """
    Ask the user to choose an arithmetic operation.
    Only accepts the four basic operators to match the exercise spec.
    """
    allowed = {"+", "-", "*", "/"}
    print("Choose operation: + (plus), - (subtraction), * (times by), / (divided by)")
    while True:
        op = input("Operation (+, -, *, /): ").strip()
        if op in allowed:
            return op
        print("Invalid operation. Please enter one of: +, -, *, /")


def calculate(a: float, b: float, op: str) -> float:
    """
    Perform the arithmetic operation safely.
    Division by zero is handled by raising a clear error that the caller catches.
    """
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            # Avoid crashing: signal the issue to the caller with a specific exception.
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    raise ValueError(f"Unsupported operation: {op}")


def main() -> None:
    """Entry point: read inputs, compute the result, and print it in the requested format."""
    print("Simple Calculator")
    x = read_number("Enter first number: ")
    y = read_number("Enter second number: ")
    op = read_operation()

    try:
        result = calculate(x, y, op)
        print(f"Result: {x} {op} {y} = {result}")
    except ZeroDivisionError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
