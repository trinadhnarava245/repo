n = abs(int(input("Enter a number: ")))

last = n % 10

while n >= 10:
    n //= 10

first = n

print("First digit:", first)
print("Last digit:", last)