b=int(input("enter the budget="))
s=(input("enter the seasons="))

print("currency is BGN")

if b<100:
    print('destination is bulgeria')
    if s=="summer":
        print("you have to spent=",0.3*b)
    else:
        print("you have to spent=",0.7*b)
elif 100<=b<1000:
    print('destination is balkans')
    if s=="summer":
        print("you have to spent=",0.4*b)
    else:
        print("you have to spent=",0.8*b)
else:
    print('destination is europe')
    print("you have to spent=",0.9*b)