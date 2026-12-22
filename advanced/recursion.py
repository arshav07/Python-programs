def factorial(n):
    """Return n! recursively. Raises ValueError for negative integers."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


if __name__ == "__main__":
    try:
        num = int(input("Enter a non-negative integer: "))
        print(f"Factorial: {factorial(num)}")
    except ValueError as error:
        print(f"Invalid input: {error}")
    except RecursionError:
        print("Input is too large for recursive factorial.")
