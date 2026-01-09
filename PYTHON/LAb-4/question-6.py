d=int(input("enter the no. of holidays ="))
t1=127*d

t2=63*(365-d)

c=t1+t2
print("total time spent =",c,"minutes")
if c<30000:
    print("tom can not sleep well")
    print("difference from the norms =",30000-c)
else:
    print("tom can sleep well")
    print("difference from the norms =",c-30000)