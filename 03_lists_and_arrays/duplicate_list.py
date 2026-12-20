# Find duplicate elements in a list

def find_duplicates(input_list):

    duplicates = []
    seen = set()

    for item in input_list:
        if item in seen:
            duplicates.append(item)
        else:
            seen.add(item)
    return duplicates

find_duplicates = find_duplicates([1, 2, 3, 4, 5, 1, 2, 6, 7, 8, 9, 10, 3])

print(find_duplicates)  # Output: [1, 2, 3]

def find_duplicates2(input_list):
    duplicates = []

    for i in range(len(input_list)):
        if input_list[i] in input_list[i + 1:]:
         duplicates.append(input_list[i])
    return duplicates

find_duplicates2 = find_duplicates2([1, 2, 3, 4, 5, 1, 2, 6, 7, 8, 9, 10, 3])

print(find_duplicates2)  # Output: [1, 2, 3]

  
def duplicates(nums):
    dups = []
    count = 0
    left = 0
    right = len(nums) -1

    while left < right:
        if nums[left] == nums[right] and nums[left] not in dups:
            dups.append(nums[left])
            count += 1
        
        left += 1
    right -= 1

    return dups, count

print(duplicates([1, 2, 3, 4, 4, 5, 5]))
