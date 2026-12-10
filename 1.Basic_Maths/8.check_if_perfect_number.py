n= 8
m = 6
def perfect(n):
    divisor = []
    for i in range(1, n// 2+ 1):
        if n % i == 0:
            divisor.append(i)

    total = 0
    for i in divisor:
        total += i
    if total == n:
        return True
    else:
        return False

print(perfect(n))
