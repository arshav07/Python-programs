
def divide(a: float, b: float) -> float:
    """Return the result of dividing a by b."""
    return a / b


def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        result = divide(a, b)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except ValueError:
        print("Please enter valid numbers")

    else:
        print(f"Result: {result}")

    finally:
        print("Program completed")


if __name__ == "__main__":
    main()
