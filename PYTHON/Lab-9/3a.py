
n = int(input())
students =[]
for i in range(n):
    name = input()
    rollno = int(input())
    marks = int(input())
    students.append((name, rollno, marks))
max= students[0]
for s in students:
    if s[2] > max[2]:
        max = s

print(max)
