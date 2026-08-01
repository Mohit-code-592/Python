# Divisors of a Number

def divisors_of_num(num):
    divisors = []
    for i in range(1, num + 1):
        if num % i == 0:
            divisors.append(i)

    return divisors

print(divisors_of_num(12))