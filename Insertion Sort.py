def insertion_sort(arr):

    arr = arr.copy()

    for i in range(1, len(arr)):

        key = arr[i]

        j = i - 1

        while j >= 0 and arr[j] > key:

            arr[j + 1] = arr[j]

            j -= 1

        arr[j + 1] = key

    return arr


numbers = [64, 25, 12, 22, 11]

print("Original:", numbers)

print("Bubble Sort:", bubble_sort(numbers))

print("Selection Sort:", selection_sort(numbers))

print("Insertion Sort:", insertion_sort(numbers))
