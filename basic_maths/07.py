# check armstrong 

def digit_counter(num):
    count_digit = 0
    while num > 0:
        num //= 10
        count_digit += 1

    return count_digit

def calculate_pow(rem, count_digit):
    res = rem
    for i in range(count_digit - 1):
        res = res * rem
    return res


def calculate_digits_pow(num, count_digit):
    sum_of_pow = 0
    while num > 0:
        rem = num % 10
        result = calculate_pow(rem, count_digit)
        sum_of_pow += result

        num //= 10

    return sum_of_pow


def armstrong(num):
    if num == 0:
        print("num is armstrong")
        return
    
    count_digit = digit_counter(num)
    result = calculate_digits_pow(num, count_digit)

    if result == num:
        print("num is armstrong")
    else:
        print("num is not armstrong")

num = int(input("Enter num : "))
armstrong(num)

