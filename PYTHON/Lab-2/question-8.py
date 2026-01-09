c=float(input("cost ="))
r=float(input("revenue ="))
if r>c:
    print("profit =",r-c)
elif r<c:
    print("loss =",c-r)
else:
    print("Breaak even")