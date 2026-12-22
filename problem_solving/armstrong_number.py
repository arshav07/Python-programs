def is_armstrong(num):
    """Return True if num is an Armstrong number, False otherwise.

    Negative numbers return False so the '-' sign is not counted as a digit.
    """
    if num < 0:
        return False

    temp = num
    power = len(str(num))
    total = 0

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10

    return total == num


if __name__ == "__main__":
    try:
        number = int(input("Enter a number: "))
        if is_armstrong(number):
            print(f"{number} is an Armstrong number")
        else:
            print(f"{number} is not an Armstrong number")
    except ValueError:
        print("Invalid input: please enter a valid integer.")
