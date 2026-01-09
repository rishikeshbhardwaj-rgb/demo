list = [int(x) for x in input("Enter numbers: ").split()]

#sum
total = 0
for x in list:
    total += x
print("Sum:", total)

# Product
p = 1
for x in list:
    p *= x
print("Product:", p)

# Smallest
s = list[0]
for x in list:
    if x < s:
        s= x
print("Smallest:", s)
