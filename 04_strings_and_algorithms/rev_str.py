# Reverse a string

def reverse_string(s):
    return s[::-1]

str = reverse_string("Hello, World!")
print(str)  # Output: !dlroW ,olleH

def reverse_str2(s):
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

str2 = reverse_str2("Hello, World!")
print(str2)  # Output: !dlroW ,olleH


def reverse_str3(s):
    reversed_str = ""
    for i in range(len(s)):
        reversed_str += s[len(s) - 1 - i]
    return reversed_str

reverse_str3 = reverse_str3("string")

print(reverse_str3)

str1 = "hello"

print(len(str1))

# print(len(str1)-1)

# for i in range(len(str1)):
#     print(str1[i])

# for i in range(3, 7, 1):
#     print(i)

# numbers = [10, 20, 30, 40, 50]

# for i in range(len(numbers)):
#     print(i, numbers[i])

for i in range(3):
    for j in range(2):
        print(i,j)