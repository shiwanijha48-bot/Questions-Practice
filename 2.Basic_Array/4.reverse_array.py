n = 5
arr = [1, 2, 3, 4, 5]

# method 1
def rev(n, arr):
    revarr = []
    for i in range(n-1, -1, -1):
        revarr.append(arr[i])
    return revarr
# print(rev(n, arr))
# print(rev(6, [1,2,1,1,5,1]))



# method - 2
def rev2(n, arr):
    left = 0
    right = n - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr
print(rev2(n, arr))
print(rev2(6, [1,2,1,1,5,1]))
