def find_max(arr, index=0):
    if index == len(arr) - 1:
        return arr[index]

    max_rest = find_max(arr, index + 1)

    return max(arr[index], max_rest)


print(find_max([3, 10, 5, 8, 2]))
