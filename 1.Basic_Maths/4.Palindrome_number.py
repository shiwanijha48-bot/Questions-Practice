n = 12167
def palin(n):
    num = n
    rev = 0
    while n > 0:
        ld = n % 10
        rev = rev * 10 + ld
        n = n // 10
    if rev == num:
        print("true")
    else:
        print("false")

palin(n)
