n = int(input("Enter n : "))

for outer in range(n):
    for inner in range(n):
        if outer == 0 or outer == n - 1 or inner == 0 or inner == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
