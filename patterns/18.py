n = int(input("Enter n : "))

for outer in range(n):
    for first_inner in range(outer, n):
        print("*", end=" ")
    for second_inner in range(outer * 2):
        print(" ", end=" ")
    for third_inner in range(outer, n):
        print("*", end=" ")
    print()
for outer in range(n, 0, -1):
    for first_inner in range((n) - outer + 1):
        print("*", end=" ")
    for second_inner in range(outer * 2 - 2):
        print(" ", end=" ")
    for third_inner in range((n) - outer + 1):
        print("*", end=" ")
    print()
