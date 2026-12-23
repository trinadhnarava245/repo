for n in range(1, 1001):
    temp = n
    total = 0
    power = len(str(n))

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10

    if total == n:
        print(n, end=" ")