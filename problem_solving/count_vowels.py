
def count_vowels(text: str) -> int:
    """Return the number of vowels in a string."""

    vowels = "aeiou"
    count = 0

    for char in text.lower():
        if char in vowels:
            count += 1

    return count


def main():
    text = input("Enter a string: ")

    result = count_vowels(text)

    print(f"Number of vowels: {result}")


if __name__ == "__main__":
    main()
