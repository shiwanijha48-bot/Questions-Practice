n = 1234
def count(n):
    c = 0
    while n > 0:
        c += 1
        n = n //10
    return c


def count2(n):
    return len(str(n))
# print(count2(n))


from math import *
def count3(n):
    return int(log10(n)+1)
print(count3(n))
