# count no of odd digit of a number

def count_digit(num):
    counter = 0
    while num > 0:
        rem = num % 10
        num //= 10
        
        if rem % 2 != 0:
            counter += 1

    return counter

print(count_digit(12345))

