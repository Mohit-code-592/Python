n = int(input("Enter n : "))

num = 1
for outer in range(1, n + 1):
    for inner in range(1, outer + 1):
        print(num, end=" ")
        num += 1
    print()
