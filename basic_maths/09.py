# Check for Prime Number

def check_prime(num):
    if num < 2:
        print("not prime")
        return

    for i in range(2, num):
        if num % i == 0:
            print("not prime")
            return
    else:
        print("prime")

num = int(input("Enter num : "))
check_prime(num)