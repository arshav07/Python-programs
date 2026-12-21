def remove_duplicates(arr):

    result = []

    for number in arr:

        if number not in result:
            result.append(number)

    return result


arr = [10, 20, 20, 30, 40, 40, 50]

print("Original list:", arr)

print("List after removing duplicates:",
      remove_duplicates(arr))
