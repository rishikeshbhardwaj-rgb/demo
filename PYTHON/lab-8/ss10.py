s = input("Enter hyphen-separated words: ")
w = s.split('-')
for i in range(len(w)):
    for j in range(i+1, len(w)):
        if w[i] > w[j]:
            w[i], w[j] = w[j], w[i]

print('-'.join(w))
