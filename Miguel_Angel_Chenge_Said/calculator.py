def calculator(num1, num2, operation):
    """
    A basic calculator function that performs arithmetic operations.
    
    Args:
        num1 (float): First number
        num2 (float): Second number  
        operation (str): The arithmetic operation ('plus', 'substraction', 'times', 'divided')
    
    Returns:
        float: Result of the arithmetic operation
    """
    
    if operation.lower() == 'plus':
        return num1 + num2
    elif operation.lower() == 'substraction':
        return num1 - num2
    elif operation.lower() == 'times':
        return num1 * num2
    elif operation.lower() == 'divided':
        if num2 == 0:
            raise ValueError("Error: Division by zero is not allowed!")
        return num1 / num2
    else:
        raise ValueError("Error: Invalid operation! Use 'plus', 'substraction', 'times', or 'divided'")


def main():
    """
    Main function to handle user input and run the calculator interactively.
    """
    print("=== Basic Calculator ===")
    print("Available operations: plus, substraction, times, divided")
    print("Type 'quit' to exit the calculator\n")
    
    while True:
        try:
            # Get user input
            user_input = input("Enter 'quit' to exit, or press Enter to continue: ").strip().lower()
            
            if user_input == 'quit':
                print("Thanks for using the calculator!")
                break
            
            # Get first number
            num1 = float(input("Enter the first number: "))
            
            # Get second number
            num2 = float(input("Enter the second number: "))
            
            # Get operation
            operation = input("Enter the operation (plus, substraction, times, divided): ").strip()
            
            # Calculate result
            result = calculator(num1, num2, operation)
            
            print(f"Result: {num1} {operation} {num2} = {result}\n")
            
        except ValueError as e:
            print(f"{e}\n")
        except KeyboardInterrupt:
            print("\nCalculator interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")


if __name__ == "__main__":
    main()