
def reverse_string(text: str) -> str:
    """Return the given string in reverse order."""
    return text[::-1]


def main():
    text = input("Enter a string: ")

    result = reverse_string(text)

    print("Reversed string:", result)


if __name__ == "__main__":
    main()
