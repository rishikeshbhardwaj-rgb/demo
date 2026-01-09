n=int(input("enter the five digit number ="))

a=n%10
b=(n//10)%10
c=(n//100)%10
d=(n//1000)%10
e=(n//10000)

N=(a*10000)+(b*1000)+(c*100)+(d*10)+e

print(N)

if N==n :
    print("a palindrome")
else:
    print("not a palindrome")
