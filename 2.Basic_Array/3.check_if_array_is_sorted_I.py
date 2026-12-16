n = 5
arr = [1, 2, 3, 4, 5]



def sortedarr(n, arr):
    for i in range(n-1):
        if arr[i] > arr[i+1]:
            return False
    return True
print(sortedarr(n, arr))
