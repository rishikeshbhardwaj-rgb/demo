a=float(input("Salary ="))
s=a+0.2*a+0.05*a+0.1*a
# s is gross salary
if s<=300000:
    print("income tax = 0")
elif 300000<s<=1000000:
    print("income tax =",0.1*s)
elif 1000000<s<=2500000:
    print("income tax =",0.2*s)
else:
    print("income tax =",0.3*s)