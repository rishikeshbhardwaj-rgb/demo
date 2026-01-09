n = int(input("numbers of pounds ="))
c=int(input("amount of cash tendered ="))
if c<n*2.50:
    print("you owe $",n*2.5-c,"more")
else:
    print("your change = $",c-n*2.5)