def second_largest(arr):

    unique_numbers = list(set(arr))

    if len(unique_numbers) < 2:
        return None

    unique_numbers.sort(reverse=True)

    return unique_numbers[1]


arr = [10, 20, 40, 30, 40, 50]

result = second_largest(arr)

if result is None:
    print("Second largest element does not exist")
else:
    print("Second largest element:", result)
