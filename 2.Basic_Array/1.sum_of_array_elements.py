n = 5
arr = [1, 2, 3, 4, 5]

def sumarr(n, arr):
    total = 0
    for i in range(0, n):
        total = total + arr[i]
    return total
print(sumarr(n, arr))
print(sumarr(6, [1, 2, 1, 1, 5, 1]))
