s=input("shape =")
if s=="square":
    a=float(input("side length ="))
    print(f"area of square = {a**2:.3f}")
elif s=="rectangle":
    b=float(input("enter the length ="))
    c=float(input("enter the breadth ="))
    print(f"area of rectangle = {b*c:.3f}")
elif s=="circle":
    r=float(input("enter the radius ="))
    print(f"area of circle = {3.14*r**2:.3f}")
else:
    if s=="triangle":
        d=float(input("enter the base ="))
        h=float(input("enter the height ="))
        print(f"area of triangle = {0.5*d*h:.3f}")
