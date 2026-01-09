a= int(input("number = "))
total_minute=a//60
h=total_minute//60
m=total_minute-(h*60)
s=a-(total_minute*60)
print(h,"hours",m,"minutes",s,"seconds")