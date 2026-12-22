def selection_sort(arr):
    """Return a new list sorted in ascending order using Selection Sort."""
    result = arr.copy()
    n = len(result)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if result[j] < result[min_index]:
                min_index = j

        result[i], result[min_index] = result[min_index], result[i]

    return result


if __name__ == "__main__":
    numbers = [64, 25, 12, 22, 11]
    print(f"Original: {numbers}")
    print(f"Selection Sort: {selection_sort(numbers)}")
