
def is_palindrome(text):
    """Return True if the text is a palindrome, ignoring letter case."""
    text = text.lower()
    return text == text[::-1]


def main():
    word = input("Enter a word: ")

    if is_palindrome(word):
        print("It is a palindrome")
    else:
        print("It is not a palindrome")


if __name__ == "__main__":
    main()
