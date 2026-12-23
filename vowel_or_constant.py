ch = input("Enter a character: ")

if len(ch) != 1 or not ch.isalpha():
    print("Invalid input")
elif ch in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")