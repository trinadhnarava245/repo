n = abs(int(input("Enter a number: ")))
product = 1

if n == 0:
    product = 0

while n > 0:
    digit = n % 10
    product *= digit
    n //= 10

print("Product of digits:", product)