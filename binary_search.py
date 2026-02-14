def binary_search(l, r, x):
    while l<=r:
        mid = (l + r)//2

        if mid == x:
            return mid
        
        elif mid < x:
            l = mid + 1
        elif mid > x:
            r = mid - 1
        
    return -1

arr = [1,2,3,4,5,6,7,8,9]
x = 7

print(binary_search(arr[0], arr[len(arr)-1], x))