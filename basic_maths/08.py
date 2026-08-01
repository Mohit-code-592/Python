# Check for Perfect Number

def perfect_num(num):
    if num <= 1:
        print("not perfect num")
        return
    
    total = 0
    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        print("this is perfect num")
    else:
        print("this is not perfect num")

num = int(input("Enter num : "))
perfect_num(num)