def is_palindrome(text):

    text = text.lower()

    if text == text[::-1]:
        return True

    return False


word = input("Enter a word: ")

if is_palindrome(word):
    print("It is a palindrome")
else:
    print("It is not a palindrome")
