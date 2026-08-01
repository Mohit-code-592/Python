# reverse a number

def reverse_num(num):
    rev = 0
    while num > 0:
        rem = num % 10
        rev = rev * 10 + rem
        num //= 10

    return rev

print(reverse_num(12345))
