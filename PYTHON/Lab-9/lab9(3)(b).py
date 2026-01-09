n=int(input(""))
a=[]
for i in range(n):
    name=input("")
    rollno=int(input(""))
    marks=int(input(""))
    b=(name,rollno,marks)
    a=a.append(b)
for i in range(n-1):
    for j in range(i+1, n):
        if a[i][2] < a[j][2]:
            a[i], a[j] = a[j], a[i]
rank = 1
for s in a:
      print("Name:", s[0], "Rank:", rank)
      rank += 1



