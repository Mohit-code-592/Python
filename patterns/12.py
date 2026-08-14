n = int(input("Enter n : "))

for outer in range(1, n + 1):
    for first_inner in range(1, outer + 1):
        print(first_inner, end=" ")
    for second_inner in range(1, 2 * (n - outer) + 1):
        print(" ", end=" ")
    for third_inner in range(outer, 0, -1):
        print(third_inner, end=" ")
    print()
    
