n = int(input("Enter n : "))

for outer in range(1, n + 1):
    for first_inner in range(1, n - outer + 1):
        print(" ", end=" ")
    for second_inner in range(1, outer + 1):
        print("*", end=" ")
    for third_inner in range(1, outer):
        print("*", end=" ")
    print()
for outer in range(1, n + 1):
    for first_inner in range(1, outer):
        print(" ", end=" ")
    for second_inner in range(1, n - outer + 2):
        print("*", end=" ")
    for third_inner in range(outer, n):
        print("*", end=" ")
    print()
