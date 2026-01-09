text = input("Enter text: ")
shift = int(input("Enter shift: "))
res = ""
lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for ch in text:
    if ch in lower:
        pos = 0
        for i in range(26):
            if lower[i] == ch:
                pos = i
                break
        pos1 = (pos + shift) % 26
        res += lower[pos1]
    elif ch in upper:
        pos = 0
        for i in range(26):
            if upper[i] == ch:
                pos = i
                break
        pos1 = (pos + shift) % 26
        res += upper[pos1]
    else:
        res += ch
print("Cipher Text:", res)
