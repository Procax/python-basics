def revstrvowels(s):
    chars = list(s)
    vovels = "aeiouAEIOU"
    left = 0
    right = len(chars) - 1

    while left < right:
        if chars[left] not in vovels:
            left+=1

        elif chars[right] not in vovels:
            right-=1

        else:
            chars[left], chars[right] = chars[right], chars[left]
            left+=1
            right-=1

    return "".join(chars)

print(revstrvowels("icecream"))
