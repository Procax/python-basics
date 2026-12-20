def sec_largest(nums):
    number = sorted(set(nums))
    sec_large = number[-2]
    return sec_large

print(sec_largest([1, 4, 3, 2, 9,7, 8]))

def sec_largest1(nums):
    first = second = float("-inf")

    for num in nums:
        if num > first:
            second = first
            first = num

        elif first > num > second:
            second = num

    return second if second != float("-inf") else None


print(sec_largest1([6, 3, 9, 1, 0, 4, 2, 6, 5, 7]))

def seclarge2(nums):
    number1 = sorted(set(nums))
    return number1[-2] if len(number1) >= 2 else None

print(seclarge2([10, 20, 4, 45, 99, 99]))  # Output: 45

