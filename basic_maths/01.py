# count all digit of a number

def count_digit(num):
    counter = 0
    while num > 0:
        num //= 10
        counter += 1

    return counter

print(count_digit(12345))

