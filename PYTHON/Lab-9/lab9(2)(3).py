#Take a list of integers as input. Find the square of numbers that are in the range of 10-20,
#leave the rest as they are in the resultant list.
a=list(map(int,input().split()))
a=[x*x if 10<=x<=20 else x for x in a]
print(a)