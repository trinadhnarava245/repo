amount = float(input("Enter order amount: "))

if amount >= 2000:
    discount = amount * 0.20
elif amount >= 1000:
    discount = amount * 0.10
elif amount >= 500:
    discount = amount * 0.05
else:
    discount = 0

total = amount - discount

print("Order amount:", amount)
print("Discount:", discount)
print("Final bill:", total)