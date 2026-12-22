
def check_result(mark: int) -> str:
    """Return the result based on marks between 0 and 100."""

    if not 0 <= mark <= 100:
        raise ValueError("Marks must be between 0 and 100.")

    if mark >= 50:
        return "Pass"

    return "Fail"


def main():
    try:
        mark = int(input("Enter mark: "))
        result = check_result(mark)
        print(result)

    except ValueError as error:
        print("Invalid input:", error)


if __name__ == "__main__":
    main()
