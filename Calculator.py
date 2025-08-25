import random
import string

print("=== Password Generator ===")

length = int(input("Enter the desired length of the password: "))


print("\nChoose password complexity level:")
print("1. Only Letters (a-z, A-Z)")
print("2. Letters and Numbers (a-z, A-Z, 0-9)")
print("3. Strong (Letters, Numbers, and Special Characters)")

choice = input("Enter choice (1/2/3): ")


if choice == '1':
    characters = string.ascii_letters
elif choice == '2':
    characters = string.ascii_letters + string.digits
elif choice == '3':
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice! Defaulting to Strong password.")
    characters = string.ascii_letters + string.digits + string.punctuation

password = ""


for i in range(length):
    password = password + random.choice(characters)


print("\nYour Generated Password is:")
print(password)

print("\nTip: Save your password in a safe place!")
