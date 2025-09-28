def is_palindrome(text):
    cleaned = ''.join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]

def find_palindromes_in_list(words):
    return [word for word in words if is_palindrome(word)]

if __name__ == "__main__":
    test_words = ["racecar", "hello", "noon", "python", "madam", "world"]
    print("Checking words for palindromes:")
    for word in test_words:
        result = "is" if is_palindrome(word) else "is not"
        print(f"'{word}' {result} a palindrome")

    print(f"\nPalindromes found: {find_palindromes_in_list(test_words)}")