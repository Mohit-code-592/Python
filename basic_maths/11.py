# GCD of Two Numbers

def find_gcd(num1, num2):
    small_num = None
    if num1 < num2:
        small_num = num1
    else:
        small_num = num2

    largest = 1
    for i in range(1, small_num + 1):
        if num1 % i == 0 and num2 % i == 0:
            largest = i

    return largest

print(find_gcd(36, 12))
