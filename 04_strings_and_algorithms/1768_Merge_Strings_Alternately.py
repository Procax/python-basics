def merge(w1, w2):
    result = []
    i = 0
    j = 0

    while i< len(w2) or j < len(w2):
        if i < len(w1):
            result.append(w1[i])
            i+=1

        if j < len(w2):
            result.append(w2[j])
            j+=1

    return "".join(result)

print(merge("abc", "pqr"))

def merge2(w1, w2):
    res = ""

    for i in range(max((len(w1)), len(w2))):
        if i < len(w1):
            res += w1[i]

        if i < len(w2):
            res += w2[i]

    return res
print(merge2("abc", "pqr"))
