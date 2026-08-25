#find the second largest and second min element in array

def second_largest(arr):
    flargest = arr[0]
    slargest = float('-inf')

    for i in range(1, len(arr)):
        if flargest < arr[i]:
            slargest = flargest
            flargest = arr[i]

        if slargest < arr[i] and arr[i] != flargest:
            slargest = arr[i]

    return slargest

def second_smallest(arr):
    fsmallest = arr[0]
    ssmallest = float('inf')

    for i in range(1, len(arr)):
        if fsmallest > arr[i]:
            ssmallest = fsmallest
            fsmallest = arr[i]

        if ssmallest > arr[i] and arr[i] != fsmallest:
            ssmallest = arr[i]

    return ssmallest

arr = [3,2,5,1,7,7,2,8]

res = [second_largest(arr), second_smallest(arr)]
print(res)

