n=int(input("number ="))
a=n
i=0

while n>0:
    i=i*10+n%10
    n=n//10
print(i)

if i==a:
    print("a palindrome")
else:
    print("not a plaindrome")
