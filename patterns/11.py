n = int(input("Enter n : "))

for outer in range(1, n + 1):
    for inner in range(1, outer + 1):
        if (outer + inner) % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()
