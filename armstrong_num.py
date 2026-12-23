n = int(input("Enter a number: "))
temp = n
total = 0
power = len(str(n))

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if n == total:
    print("Armstrong number")
else:
    print("Not an Armstrong number")