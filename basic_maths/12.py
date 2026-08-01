# LCM of two numbers

def find_lcm(num1, num2):
    largest = None
    if num1 > num2:
        largest = num1
    else:
        largest = num2

    #updation mein largest isliye h kyuke largest se start ho rha hai toh wo apne multipliers ko hi dive krrr payenga na ki har value ko toh har sare value hck krne ki jrurat hi nhi hai
    for i in range(largest, (num1 * num2) + 1, largest):
        if i % num1 == 0 and i % num2 == 0:
            return i

print(find_lcm(4, 6))
