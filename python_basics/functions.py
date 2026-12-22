
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = add(num1, num2)

    print("Sum =", result)


if __name__ == "__main__":
    main()
