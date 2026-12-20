def pali(str):
    return str == str[:: -1]

print(pali("racecar"))

def is_palindrome_two_pointers(text):
    left = 0 
    right = len(text) - 1

    while left < right:
        if text[left] != text[right]:
            return False

        left += 1
        right -= 1

    return True

print(is_palindrome_two_pointers("madam"))