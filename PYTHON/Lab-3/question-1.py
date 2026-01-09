x1=float(input('enter the value of x1:'))
x2=float(input('enter the value of x2:'))
x3=float(input('enter the value of x3:'))
y1=float(input('enter the value of y1:'))
y2=float(input('enter the value of y2:'))
y3=float(input('enter the value of y3:'))

s1=((x1-x2)**2+(y1-y2)**2)**0.5
s2=((x2-x3)**2+(y2-y3)**2)**0.5
s3=((x3-x1)**2+(y3-y1)**2)**0.5

s=(s1+s2+s3)/2
area=(s*(s-s1)*(s-s2)*(s-s3))**0.5

if s1+s2<s3 or s1+s3<s2 or s2+s3<s1:
   print("given triangle is not a valid triangle")
else:
   print("area =",area)

