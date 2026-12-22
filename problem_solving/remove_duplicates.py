def remove_duplicates(arr):
    """Return a new list with duplicates removed, preserving order."""
    result = []

    for number in arr:
        if number not in result:
            result.append(number)

    return result


def main():
    arr = [10, 20, 20, 30, 40, 40, 50]

    print("Original list:", arr)
    print("List after removing duplicates:", remove_duplicates(arr))


if __name__ == "__main__":
    main()