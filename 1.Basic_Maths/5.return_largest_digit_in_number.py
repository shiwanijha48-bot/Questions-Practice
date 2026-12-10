n = 9987674643687
def largest(n):
    maxi= float('-inf')
    while n > 0:
        ld = n % 10 # Extracts last digit.
        maxi = max(maxi, ld)
        n = n // 10 # Removes last digit.
    return maxi
print(largest(n))
