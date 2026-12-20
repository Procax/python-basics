# def twopoint(arr):
#     left = 0
#     right = len(arr) - 1

#     while left < right:
#         arr[left], arr[right] = arr[right], arr[left]

#         left += 1
#         right -= 1
#     return arr

# print(twopoint([7, 5, 9, 3, 0, 1]))

def pairtarget(arr):
    left = 0
    right = len(arr) - 1
    target = 10

    while left < right:
        if arr[left] + arr[right] != target:
            left += 1
            right -= 1    
        return arr[left], arr[right]


print(pairtarget([1 , 3, 4, 7, 6, 2 ]))
