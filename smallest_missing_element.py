def smallest_missing_element(arr):
    if not arr:
        return -1
    for i in range(len(arr)):
        if arr[i+1]-arr[i] > 1:
            return arr[i]+1

arr = [0,1,2,6,9,11,15]
print(smallest_missing_element(arr))