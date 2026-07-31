ch = input("Enter ch : ")

for outer in range(ord('A'), ord(ch) + 1):
    for inner in range(ord('A'), outer + 1):
        print(chr(outer), end=" ")
    print()
