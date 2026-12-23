n = input("Enter a number: ")

for i in range(10):
    count = n.count(str(i))

    if count > 0:
        print(i, "appears", count, "times")