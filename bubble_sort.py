def bubble_sort(arr):
    """Return a new list sorted in ascending order using Bubble Sort."""
    result = arr.copy()
    n = len(result)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True

        # Stop early if the list is already sorted.
        if not swapped:
            break

    return result


if __name__ == "__main__":
    numbers = [64, 25, 12, 22, 11]
    print(f"Original: {numbers}")
    print(f"Bubble Sort: {bubble_sort(numbers)}")
