# find the largest element in array
def largest(arr):
    largest_element = arr[0]
    for i in arr:
        if largest_element < i:
            largest_element = i
    return largest_element

arr = [1,2,4,5,3,0]
print(largest(arr))
