# Count of Prime Numbers till N

def prime_numbers(num):
    if num < 2:
        print("ther is no prime numbers")
        return

    for i in range(2, num):
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break

        if is_prime:
            print(i, end=" ")

num = int(input("Enter num : "))
prime_numbers(num)
