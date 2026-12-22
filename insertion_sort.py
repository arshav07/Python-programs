def insertion_sort(arr):
    """Return a new list sorted in ascending order using Insertion Sort."""
    result = arr.copy()

    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result


if __name__ == "__main__":
    numbers = [64, 25, 12, 22, 11]
    print(f"Original: {numbers}")
    print(f"Insertion Sort: {insertion_sort(numbers)}")
