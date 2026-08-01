# check num is palindrome or not

def reverse_num(num):
    rev = 0
    while num > 0:
        rem = num % 10
        rev = rev * 10 + rem
        num //= 10

    return rev

def palindrome(num):
    result = reverse_num(num)
    if result == num:
        print("num is palindrome")
    else:
        print("not palindrome")

num = int(input("Enter n : "))
palindrome(num)
