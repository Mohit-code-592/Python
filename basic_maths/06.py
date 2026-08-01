# factorial of a given number

def fact_num(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

print(fact_num(5))