n = int(input("Enter n : "))

for outer in range(n * 2 - 1):
    for inner in range(n * 2 - 1):
        if outer == 0 or outer == (n * 2) - 2 or inner == 0 or inner == (n * 2) - 2:
            print(n, end=" ")
        elif outer == 1 or outer == (n * 2) - 3 or inner == 1 or inner == (n * 2) - 3:
            print(n - 1, end=" ")
        elif outer == 2 or outer == (n * 2) - 4 or inner == 2 or inner == (n * 2) - 4:
            print(n - 2, end=" ")
        elif outer == 3 or outer == (n * 2) - 5 or inner == 3 or inner == (n * 2) - 5:
            print(n - 3, end=" ")
        else:
            print(n - 4, end=" ")

    print()
        