n=int(input())
a=[]
for i in range(n):
    name=input("")
    rollno=int(input(""))
    marks=int(input(""))
    b=(name,rollno,marks)
    a.append(b)
max=a[0]
for j in a:
    if(j[2]>max[2]):
        max=j
print(max)



