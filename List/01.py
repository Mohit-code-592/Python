# Sum of Array Elements
def sum_array(nums):
    total = 0
    for i in nums:
        total += i

    return total

nums = [1,2,3,4,5]
print(sum_array(nums))

