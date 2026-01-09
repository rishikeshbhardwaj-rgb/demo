a=int(input("enter the coefficient of x^2 ="))
b=int(input("enter the coefficient of x ="))
c=int(input("enter the value of constant term ="))

D=(b**2)-(4*a*c)

if a==0:
    print("invalid input")
elif D<0:
    print("weare not calculating complex roots")
else:
    print("solution 1 =",(((-1*b)+(D)**0.5)/2*a))
    print("solution 2 =",(((-1*b)-(D)**0.5)/2*a))