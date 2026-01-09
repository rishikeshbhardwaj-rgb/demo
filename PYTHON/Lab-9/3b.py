
n = int(input())
students = []

for i in range(n):
    name = input()
    rollno = int(input())
    marks = int(input())
    students.append((name, rollno, marks))
for i in range(n-1):
    for j in range(i+1, n):
        if students[i][2] < students[j][2]:
            students[i], students[j] = students[j], students[i]
rank = 1
for s in students:
      print("Name:", s[0], "Rank:", rank)
      rank += 1



