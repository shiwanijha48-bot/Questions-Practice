# method - 1
def gcd(n1,n2):
    mini = min(n1, n2)
    for i in range(mini, 0, -1):
        if n1 % i == 0 and n2 % i == 0:
            return i
print(gcd(6, 12))

#  method - 2
def gcdmethod(a, b):
    while b:
        a, b = b, a % b
    return a
print(gcdmethod(6, 12))
