#Take a list of strings as input, convert all the strings into upper case, if they have the first
#character as lower case, leave the rest as they are.
a=list(map(str,input().split()))
a=[x.upper() if x[0].islower() else x for x in a]
print(a)