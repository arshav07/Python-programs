def gcd(a, b):
    """Return the non-negative greatest common divisor using Euclid's algorithm."""
    x, y = abs(a), abs(b)

    while y != 0:
        x, y = y, x % y

    return x


def lcm(a, b):
    """Return the non-negative least common multiple of a and b."""
    common_divisor = gcd(a, b)
    if common_divisor == 0:
        return 0

    return abs(a * b) // common_divisor


if __name__ == "__main__":
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print(f"GCD: {gcd(a, b)}")
        print(f"LCM: {lcm(a, b)}")
    except ValueError:
        print("Invalid input: please enter valid integers.")
