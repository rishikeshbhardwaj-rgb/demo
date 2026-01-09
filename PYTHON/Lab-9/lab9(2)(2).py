#2. Take a list of integers as input. Find the square of only the +ve integers in the list, the rest
#are converted to 0s. 
a=list(map(int,input().split()))
a=[x*x if x>0 else 0 for x in a]
print(a)