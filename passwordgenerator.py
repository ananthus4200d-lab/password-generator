import random
import string

# Take user input
length = int(input("Enter password length: "))

print("\nChoose complexity:")
print("1. Only Letters")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Symbols")

choice = input("Enter choice (1/2/3): ")

# Define character sets
letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

# Decide character pool
if choice == '1':
    characters = letters
elif choice == '2':
    characters = letters + numbers
elif choice == '3':
    characters = letters + numbers + symbols
else:
    print("Invalid choice! Using default (Letters + Numbers)")
    characters = letters + numbers

# Generate password
password = ''.join(random.choice(characters) for _ in range(length))

# Display result
print("\nGenerated Password:", password)