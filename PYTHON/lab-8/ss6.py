nums = []
while True:
    n = int(input("Enter number "))
    if n == -1:
        break
    if 1 <= n <= 10:
        nums.append(n)

t = len(nums)
for i in range(1, 11, 2):
    count = 0
    for n in nums:
        if i <= n <= i+1:
            count += 1
    percent = (count / t * 100) if t != 0 else 0
    print(f"{i}-{i+1}: {'# ' * count}{percent:.2f}%")


