# Remove duplicates without using set
def dup(nums):
    res = []
    for num in nums:
        if num not in res:
            res.append(num)


    return res


print(dup([1, 2, 3, 4, 5, 6, 2, 1, 5, 9, 9, 8]))