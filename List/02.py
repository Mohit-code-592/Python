# Count of odd numbers in array

def count_odd(nums):
    count = 0
    for i in nums:
        if i % 2 != 0:
            count += 1

    return count

nums =  [1,2,3,4,5]
print(count_odd(nums))
