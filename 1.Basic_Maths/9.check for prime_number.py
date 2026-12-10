n = 5
def prime(n):
    if n <= 1: # 1 is not prime, neg num also edge case
        return False
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            return False    
    return True
print(prime(5))
print(prime(8))
