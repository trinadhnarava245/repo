ch = input("Enter a character: ")

if len(ch) != 1:
    print("Invalid input")
elif ch.isupper():
    print("Uppercase letter")
elif ch.islower():
    print("Lowercase letter")
elif ch.isdigit():
    print("Digit")
else:
    print("Special character")