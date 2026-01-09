N=int(input("N ="))
if N<0:
    print("invalid input")
else:
    fact=1
    i=1
    while i<=N:
       i+=1
       fact*=i
print("factorial =",fact)


     
