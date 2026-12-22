
def linear_search(arr: list[int], key: int) -> int:
    """Return the index of key in arr, or -1 if it is not found."""

    for i in range(len(arr)):
        if arr[i] == key:
            return i

    return -1


def main():
    numbers = [10, 20, 30, 40, 50]

    try:
        key = int(input("Enter the element to search: "))

        result = linear_search(numbers, key)

        if result != -1:
            print(f"Element found at index: {result}")
        else:
            print("Element not found")

    except ValueError:
        print("Invalid input. Please enter an integer.")


if __name__ == "__main__":
    main()
