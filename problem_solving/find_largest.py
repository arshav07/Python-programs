def find_largest(arr):
    """Return the largest element, or None for an empty list."""
    if not arr:
        return None

    largest = arr[0]

    for number in arr:
        if number > largest:
            largest = number

    return largest


def main():
    arr = [10, 45, 20, 80, 35]
    print("Largest element:", find_largest(arr))


if __name__ == "__main__":
    main()