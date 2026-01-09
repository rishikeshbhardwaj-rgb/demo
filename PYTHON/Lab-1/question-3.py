x=int(input("enter the value of x :"))
y=int(input("enter the value of y :"))
if x<0 or y<0 :
    print("invalid input")
else:
    if y%x==0:
        print("y is divisible by x")
    else:
        print("y is not divisible by x")