paragraph = input()
vowels = "aeiouAEIOU"
f = {}
for ch in paragraph:
    if ch in vowels:
        ch=ch.lower()
        if ch in f:
          f[ch] =f[ch] + 1
        else:
           f[ch]=1
sort = dict(sorted(f.items(), key=lambda x: x[1]))
print(sort)

