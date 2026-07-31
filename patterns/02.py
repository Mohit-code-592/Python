n = int(input("Enter n : "))

for outer in range(1, n + 1):
    for inner in range(1, outer + 1):
        print("*", end=" ")
    print()


def pythonic_way(n):
    for i in range(1, n + 1):
        print("* " * i)

pythonic_way(n)


