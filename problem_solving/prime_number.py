

from math import isqrt


def is_prime(num: int) -> bool:
    """Return True if num is prime, otherwise False."""

    if num <= 1:
        return False

    for i in range(2, isqrt(num) + 1):
        if num % i == 0:
            return False

    return True


def main():
    try:
        num = int(input("Enter a number: "))

        if is_prime(num):
            print("Prime number")
        else:
            print("Not a prime number")

    except ValueError:
        print("Invalid input. Please enter an integer.")


if __name__ == "__main__":
    main()
