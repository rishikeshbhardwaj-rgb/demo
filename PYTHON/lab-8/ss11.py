s = input("Enter paragraph: ")
upper = lower = digit = special = 0
for ch in s:
    if 'A' <= ch <= 'Z':
        upper += 1
    elif 'a' <= ch <= 'z':
        lower += 1
    elif '0' <= ch <= '9':
        digit += 1
    else:
        special += 1
print(upper)
print(lower)
print( digit)
print( special)
