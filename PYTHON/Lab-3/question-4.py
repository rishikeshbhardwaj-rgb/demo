n=int(input("enter the 3 digit number ="))

a=n%10
b=(n//10)%10
c=(n//100)

s=a+b+c

print("sum =",s)

if s%3==0:
    print("sum of given numbers is divisible by 3")
else:
    print("sum of given numbers is not divisible by 3")