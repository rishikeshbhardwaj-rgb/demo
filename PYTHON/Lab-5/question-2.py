a=int(input("+ve number ="))
i=0
sum=0
while i>=0:
    b=(a//(10**i))
    c=(a//(10**i))%10
    if b==0:
        break
    i+=1
    sum+=c

print("sum =",sum)