#Take a list of positive integers as input in a list and perform the following operations:
#1. Remove duplicate elements. Do not use sets or any other in-built functions except len().
#2. Remove duplicate elements by typecasting into sets and displaying resulting elements in the
#same order as they appear in the input list. 
a=list(map(int,input().split()))
b=[]
for x in a:
    if x in b:
        continue
    else:
        b=b+[x]
print(b)


