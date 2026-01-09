N = int(input("Enter N: "))
a = 1
b = 1
count = 1

while count <= N:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    count += 1
