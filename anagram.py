# Problem: Given two strings, return True if one is an anagram of the other (same letters, same counts), else False.
# Example: "listen" and "silent" -> True

def is_anagram(a, b):
    # Sorting both strings puts identical letters into the same order
    # If the sorted results match, the strings are anagrams
    return sorted(a.lower()) == sorted(b.lower())

print(is_anagram("listen", "silent"))  # True
