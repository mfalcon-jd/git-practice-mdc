#!/usr/bin/env python3
"""
Simple Calculator Script
Allows user to perform basic arithmetic operations on two numbers
"""

def calculator():
    """Main calculator function"""
    print("=" * 50)
    print("Welcome to the Simple Calculator")
    print("=" * 50)
    
    # Get first number
    while True:
        try:
            num1 = float(input("\nEnter the first number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    # Get second number
    while True:
        try:
            num2 = float(input("Enter the second number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    
    # Display operation options
    print("\nAvailable operations:")
    print("1. plus")
    print("2. subtraction")
    print("3. times by")
    print("4. divided by")
    
    # Get operation choice
    while True:
        operation = input("\nChoose an operation (1-4 or enter operation name): ").strip().lower()
        
        if operation in ['1', 'plus', '+']:
            result = num1 + num2
            op_name = "plus"
            break
        elif operation in ['2', 'subtraction', '-']:
            result = num1 - num2
            op_name = "subtraction"
            break
        elif operation in ['3', 'times by', '*']:
            result = num1 * num2
            op_name = "times by"
            break
        elif operation in ['4', 'divided by', '/']:
            if num2 == 0:
                print("Error: Cannot divide by zero. Please try again.")
                continue
            result = num1 / num2
            op_name = "divided by"
            break
        else:
            print("Invalid operation. Please choose 1-4 or enter a valid operation name.")
    
    # Display result
    print("\n" + "=" * 50)
    print(f"Result: {num1} {op_name} {num2} = {result}")
    print("=" * 50)
    
    # Ask if user wants to perform another calculation
    again = input("\nDo you want to perform another calculation? (yes/no): ").strip().lower()
    if again in ['yes', 'y']:
        calculator()
    else:
        print("Thank you for using the calculator!")


if __name__ == "__main__":
    calculator()
