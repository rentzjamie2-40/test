from collections import Counter

def is_anagram(word1, word2):
    word1_clean = word1.lower().replace(' ', '')
    word2_clean = word2.lower().replace(' ', '')
    return Counter(word1_clean) == Counter(word2_clean)

def find_anagrams(word, word_list):
    anagrams = []
    word_sorted = sorted(word.lower().replace(' ', ''))

    for candidate in word_list:
        candidate_sorted = sorted(candidate.lower().replace(' ', ''))
        if candidate_sorted == word_sorted and candidate.lower() != word.lower():
            anagrams.append(candidate)

    return anagrams

def group_anagrams(words):
    anagram_groups = {}

    for word in words:
        key = ''.join(sorted(word.lower()))
        if key not in anagram_groups:
            anagram_groups[key] = []
        anagram_groups[key].append(word)

    return [group for group in anagram_groups.values() if len(group) > 1]

if __name__ == "__main__":
    print("Checking if two words are anagrams:")
    pairs = [("listen", "silent"), ("hello", "world"), ("evil", "vile")]
    for word1, word2 in pairs:
        result = "are" if is_anagram(word1, word2) else "are not"
        print(f"'{word1}' and '{word2}' {result} anagrams")

    print("\nFinding anagrams in a list:")
    word_list = ["listen", "silent", "hello", "enlist", "world", "tinsel"]
    target = "listen"
    anagrams = find_anagrams(target, word_list)
    print(f"Anagrams of '{target}': {anagrams}")

    print("\nGrouping anagrams:")
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    groups = group_anagrams(words)
    for i, group in enumerate(groups, 1):
        print(f"Group {i}: {group}")