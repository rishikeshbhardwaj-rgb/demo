n=int(input("distance ="))
shift=input("shift =")
if n<20:
    if shift=="day":
        print("cheapest price =",33.58+(37.89*n))
    else :
        print("cheapest price =",33.58+(43.17*n))
elif 20<=n<100:
    print("cheapest price =",4.32*n)
else:
    print("cheapest price =",2.88*n)
