def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Please enter valid numeric values.")
        return

    total = a + b
    print(f"The sum of {a} and {b} is {total}.")


if __name__ == "__main__":
    main()
