# find largest digit in num

def largest_digit(num):
    largest = 0
    while num > 0:
        rem = num % 10
        if rem > largest:
            largest = rem

        num //= 10

    return largest

print(largest_digit(12417281123))

