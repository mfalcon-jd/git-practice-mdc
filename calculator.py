def get_number(prompt: str) -> float:
    while True:
        raw_value = input(prompt).strip()
        try:
            return float(raw_value)
        except ValueError:
            print("Invalid number. Please try again.")


def calculate(first_number: float, second_number: float, operation: str) -> float:
    if operation == "+":
        return first_number + second_number
    if operation == "-":
        return first_number - second_number
    if operation == "*":
        return first_number * second_number
    if operation == "/":
        if second_number == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return first_number / second_number
    raise ValueError("Unsupported operation.")


def main() -> None:
    print("Simple Calculator")
    print("Choose operation: + (plus), - (subtraction), * (times by), / (divided by)")

    first_number = get_number("Enter the first number: ")
    second_number = get_number("Enter the second number: ")
    operation = input("Enter operation (+, -, *, /): ").strip()

    try:
        result = calculate(first_number, second_number, operation)
        print(f"Result: {result}")
    except ZeroDivisionError as error:
        print(error)
    except ValueError:
        print("Invalid operation. Please use one of: +, -, *, /")


if __name__ == "__main__":
    main()
