def factorial(n):

    if n < 0:
        return None

    if n == 0 or n == 1:
        return 1

    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


def main():
    number = int(input("Enter a number: "))

    result = factorial(number)

    if result is None:
        print("Factorial is not defined for negative numbers")
    else:
        print("Factorial:", result)


if __name__ == "__main__":
    main()
