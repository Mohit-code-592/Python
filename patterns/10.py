n = int(input("Enter n : "))

for outer in range(1, n + 1):
    for inner in range(1, outer + 1):
        print("*", end=" ")
    print()
for outer in range(n - 1, 0, -1):
    for inner in range(1, outer + 1):
        print("*", end=" ")
    print()
