def merge_sort(arr):
    """Return a new list sorted in ascending order using Merge Sort."""
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """Merge two sorted lists into a single sorted list stably."""
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        # Use <= so equal items from the left half come first (stability).
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    arr = [38, 27, 43, 3, 9, 82, 10]
    print(f"Original array: {arr}")
    print(f"Sorted array: {merge_sort(arr)}")
