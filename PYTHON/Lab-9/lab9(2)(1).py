# Use list comprehensions for the following.
#1. Take a list of strings as input along with a sample string. Count the number of strings that
#contains the sample string as a substring. 
a=list(map(int,input().split()))
count=0
for x in a:
    count=count+1
print(count)
