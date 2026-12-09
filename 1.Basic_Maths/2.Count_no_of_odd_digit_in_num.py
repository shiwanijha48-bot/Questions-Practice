n = 2522279
def func(n):
    c = 0
    while n > 0:
        ld = n % 10
        if ld % 2 != 0:
            c += 1
        n = n // 10
    return c
print(func(n))
