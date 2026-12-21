def move_zero_to_last(arr):
    left = 0

    for right in range(len(arr)):
        if arr[right] != 0:
            arr[right], arr[left] = arr[left], arr[right]
            left += 1
    return arr

print(move_zero_to_last([0, 1, 2, 0, 3]))