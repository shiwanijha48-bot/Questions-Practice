n1 = 4
n2 = 6

def lcm(n1, n2):
    maxi = max(n1, n2)
    while True:
        if maxi % n1 == 0 and maxi % n2 == 0:
            return maxi
        maxi += 1
print(lcm(4,6))
