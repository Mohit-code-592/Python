n = int(input("Enter n : "))

for outer in range(n, 0, -1):
    for inner in range(1, outer + 1):
        print("*", end=" ")
    print()


def pythonic(n):
    for i in range(n, 0, -1):
        print("* " * i)

pythonic(n)

