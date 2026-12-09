n = 2345
def rev(n):
    r = 0
    while n > 0:
        ld = n % 10
        r = r*10 + ld
        n = n //10
    return r
print(rev(n))
