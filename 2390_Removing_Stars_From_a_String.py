def removestars(s):
    clean = []

    for i in s:
        if i != "*":
            clean.append(i)
        elif clean:
            clean.pop()

    return "".join(clean)

print(removestars("leet**cod*e"))