N=int(input("N(give -999 to stop) ="))

count_div=0
count_not_div=0

while True:

    n=int(input("number ="))
    if n==-999:
        break
    else:
        if n%N==0:
            count_div+=1
        else:
            count_not_div +=1

print("count_div =",count_div)
print("count_not_div =",count_not_div)

        
