a=input("write the colour=")
b=input("write the mode=")
if (a=="Blue") and (b=="Steady"):
    print("clear view")
elif (a=="Blue") and (b=="Flashing"):
    print("clouds due")
elif (a=="Red") and (b=="Steady"):
    print("rain ahead")
else:
    if (a=="Red") and (b=="Flashing"):
        print ("snow instead")
