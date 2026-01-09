n=int(input("enter the 3 digit number ="))

a=n%10
b=(n//10)%10
c=(n//100)

N=(a**3)+(b**3)+(c**3)

if N==n:
    print("it is an armstrong nummber")
else:
    print("it is not an armstong number")