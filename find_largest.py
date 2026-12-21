def find_largest(arr):

    if not arr:
        return None

    largest = arr[0]

    for number in arr:

        if number > largest:
            largest = number

    return largest


arr = [10, 45, 20, 80, 35]

print("Largest element:", find_largest(arr))
