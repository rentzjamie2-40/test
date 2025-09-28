import re
from collections import Counter

def count_words(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return len(words)

def word_frequency(text):
    words = re.findall(r'\b\w+\b', text.lower())
    return dict(Counter(words))

def most_common_words(text, n=5):
    words = re.findall(r'\b\w+\b', text.lower())
    return Counter(words).most_common(n)

if __name__ == "__main__":
    sample_text = """
    Python is a powerful programming language. Python is easy to learn
    and Python has many applications in web development, data science,
    and automation. Learning Python opens many opportunities.
    """

    print(f"Total words: {count_words(sample_text)}")
    print(f"\nWord frequencies: {word_frequency(sample_text)}")
    print(f"\nTop 5 most common words: {most_common_words(sample_text)}")