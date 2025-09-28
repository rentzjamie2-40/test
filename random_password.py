import random
import string

def generate_password(length=12, include_symbols=True):
    chars = string.ascii_letters + string.digits
    if include_symbols:
        chars += string.punctuation

    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def generate_multiple_passwords(count=5, length=12):
    return [generate_password(length) for _ in range(count)]

if __name__ == "__main__":
    print("Simple password (8 chars):", generate_password(8, False))
    print("Complex password (16 chars):", generate_password(16, True))
    print("\n5 random passwords:")
    for i, pwd in enumerate(generate_multiple_passwords(), 1):
        print(f"{i}. {pwd}")