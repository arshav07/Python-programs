
def quick_sort(arr: list[int]) -> list[int]:
    """Return a new list containing the elements in sorted order."""

    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


def main():
    arr = [8, 3, 1, 7, 0, 10, 2]

    print("Original array:", arr)
    print("Sorted array:", quick_sort(arr))


if __name__ == "__main__":
    main()
