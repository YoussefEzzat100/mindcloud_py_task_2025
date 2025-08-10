# -----------------------------------------------
# Program: Secure Password Generator
# This program generates a random password containing:
# - Uppercase letters
# - Lowercase letters
# - Digits
# - Special characters
# The user specifies the password length.
# We use Python's built-in 'random' module.
# -----------------------------------------------

import random  # To generate random choices

def generate_password(length):
    # All possible characters for the password
    uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowercase = "abcdefghijklmnopqrstuvwxyz"
    digits = "0123456789"
    special_chars = "!@#$%^&*()-_=+[]{}|;:,.<>?/"

    # Combine all character sets
    all_chars = uppercase + lowercase + digits + special_chars

    # Ensure password contains at least one of each type
    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits),
        random.choice(special_chars)
    ]

    # Fill the remaining length with random choices from all characters
    for _ in range(length - 4):
        password.append(random.choice(all_chars))

    # Shuffle to avoid predictable positions
    random.shuffle(password)

    # Return the password as a string
    return "".join(password)

# Ask user for desired password length
length = int(input("Enter the desired password length: "))

# Check that length is at least 4
if length < 4:
    print("Password length must be at least 4.")
else:
    # Generate and print the password
    print("Generated password:", generate_password(length))
