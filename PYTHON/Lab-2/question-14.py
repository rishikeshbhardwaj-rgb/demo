a=float(input("income ="))
if a<=20000:
    print("set tax =",0.02*a)
elif 20000<a<=50000:
    print("set tax =",400+0.025*(a-20000))
else:
    print("set tax =",1150+0.035*(a-50000))
