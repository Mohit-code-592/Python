# check isarray sorted or not

def is_array_sorted(arr):
    for i in range(1, len(arr)):
        if not arr[i] >= arr[i - 1]:
            return False
    else:
        return True

def check_sorted(arr):
    assending = True
    desending = True

    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            assending = False

        if arr[i] > arr[i - 1]:
            desending = False

    return assending or desending

arr = [1,2,3,4,6]
print(is_array_sorted(arr))
print(check_sorted(arr))

