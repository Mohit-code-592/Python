n = int(input("Enter n : "))

for outer in range(1, n + 1):
    for first_inner in range(1, n - outer + 1):
        print(" ", end=" ")
    for second_inner in range(1, outer + 1):
        print(chr(ord('A') + second_inner - 1), end=" ")
    for third_inner in range(outer, 1, -1):
        print(chr(ord('A') + third_inner - 2), end=" ")
    print()

