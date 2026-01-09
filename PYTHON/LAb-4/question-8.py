'''
i=1
while i<=1000:
    i+=1
    if i%10==6:
        print(i,"number in the range [1 … 1000], that end in 6.")
    else:
        print(i,"number not in the range [1 … 1000], that end in 6.")

'''

for i in range (1,1001):
    if i%10==6:
        print(i,"number in the range [1 … 1000], that end in 6.")
    else:
        print(i,"number not in the range [1 … 1000], that end in 6.")