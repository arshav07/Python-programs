
def binary_search(arr: list[int], key: int) -> int:
    """
    Return the index of key in a sorted list.
    Return -1 if the key is not found.

    The input list must be sorted in ascending order.
    """

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


def main():
    arr = [10, 20, 30, 40, 50]

    try:
        key = int(input("Enter the element to search: "))

        result = binary_search(arr, key)

        if result != -1:
            print(f"Element found at index: {result}")
        else:
            print("Element not found")

    except ValueError:
        print("Invalid input. Please enter an integer.")


if __name__ == "__main__":
    main()
