n = list(map(int, input().split()))
r = []
for i in n:
    if 10<=i <=20:
        r.append(i**2)
    else:
        r.append(0)
print(r)

