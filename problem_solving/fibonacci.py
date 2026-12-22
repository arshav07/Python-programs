
def fibonacci(n: int) -> list[int]:
    """Return the first n terms of the Fibonacci sequence."""

    if n < 0:
        raise ValueError("Number of terms cannot be negative.")

    a = 0
    b = 1
    sequence = []

    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b

    return sequence


def main():
    try:
        n = int(input("Enter the number of terms: "))
        result = fibonacci(n)
        print(*result)
    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
