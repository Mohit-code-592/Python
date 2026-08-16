def rotate_array(arr, size):
    n = len(arr)
    for i in range(size):
        temp = arr[n - 1]
        for j in range(n - 2, -1, -1):
            arr[j + 1] = arr[j]
        arr[0] = temp

arr = [1,2,3,4,5,6]
rotate_array(arr, 2)
print(arr)

def rotate(arr, k):
    n = len(arr)

    k = k % n

    arr.reverse()
    arr[:k] = reversed(arr[:k])
    arr[k:] = reversed(arr[k:])

rotate(arr, 3)
print(arr)