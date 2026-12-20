# For two strings s and t, we say "t divides s" if and only if s = t + t + t + ... + t + t (i.e., t is concatenated with itself one or more times).

# Given two strings str1 and str2, return the largest string x such that x divides both str1 and str2.

 

# Example 1:

# Input: str1 = "ABCABC", str2 = "ABC"

# Output: "ABC"

# Example 2:

# Input: str1 = "ABABAB", str2 = "ABAB"

# Output: "AB"

# def gcd(s1, s2):

#     min_len = min(len(s1), len(s2))

#     for i in range(min_len, 0, -1):

#         candidate = s1[:i]

#         if len(s1) % i == 0 and len(s2) % i == 0:

#             if candidate * (len(s1) // i) == s1 and candidate * (len(s2) // i) == s2:

#                 return candidate

# print(gcd("abcabc", "abc"))

# print(gcd("ababab", "abab"))

def gcdstr(str1, str2):

    if str1 + str2 != str2 + str1:
        return ""

    def gcd (a, b):
        while b:
            a, b = b, a % b
        return a

    length = gcd(len(str1), len(str2))

    return str1[:length]

print(gcdstr("ababab", "abab"))