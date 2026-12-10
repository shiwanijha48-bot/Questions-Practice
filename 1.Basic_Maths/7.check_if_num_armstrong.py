n = 153
m = 12
def armstrong(n):
    num = n
    res = 0
    x = len(str(n))
    while n > 0:
        ld = n % 10
        res = res + ld** x
        n = n // 10
    if res == num:
        return True
    else:
        return False
print(armstrong(m))
