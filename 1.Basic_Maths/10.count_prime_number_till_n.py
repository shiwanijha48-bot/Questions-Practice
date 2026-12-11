m = 5
def prime(n):
    if n <= 1: # 1 is not prime, neg num also edge case
        return False
    for i in range(2, n // 2 + 1):
        if n % i == 0:
            return False    
    return True
def countprime(n):
    count = 0
    for i in range(2, n+1):
        if prime(i) == True:
            count += 1
    return count
print(countprime(6))
print(countprime(10))
