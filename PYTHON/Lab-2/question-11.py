a=int(input("a ="))
b=int(input("b ="))
c=int(input("c ="))

if a>=b:
    if a>=c:
        print("largest =",a)
    else:
        print("largest =",c)
else:
    if b>=c:
        print("largest =",b)
    else:
        print("largest =",c)
        
        