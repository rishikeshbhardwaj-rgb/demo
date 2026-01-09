s = input("Enter a sentence: ").lower()
A= "abcdefghijklmnopqrstuvwxyz"
flag = True
for ch in A:
    if ch not in s:
        flag = False
        break
if flag:
    print("It's a pangram")
else:
    print("Not a pangram")
