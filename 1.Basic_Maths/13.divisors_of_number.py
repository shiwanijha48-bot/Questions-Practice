n = 6
def divisors(n):
    divisor = []
    for i in range(1, n+1):
        if n % i == 0:
            divisor.append(i)
    return divisor
# print(divisors(n))
# print(divisors(8))
# print(divisors(7))

def divisors2(n):
    divisor = []
    for i in range(1, n // 2 + 1):
        if n % i == 0:
            divisor.append(i)
    divisor.append(n)
    return divisor
print(divisors2(8))
