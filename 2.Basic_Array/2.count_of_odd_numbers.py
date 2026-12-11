n = 5
arr = [1, 2, 3, 4, 5]

def countoddnum(n, arr):
    count = 0
    for i in range(n):
        if arr[i] % 2 != 0:
            count += 1
    return count
print(countoddnum(n, arr))
