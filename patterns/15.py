ch = input("Enter ch : ")

for outer in range(ord(ch), ord('A') - 1, -1):
    for inner in range(ord('A'), outer + 1):
        print(chr(inner), end=" ")
    print()
