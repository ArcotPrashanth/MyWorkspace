# Problem: Given a string s, return True if it reads the same forwards and backwards, else False.
# Example: "racecar" -> True, "hello" -> False

def is_palindrome(s):
    # Slicing with step -1 builds the reversed string
    reversed_s = s[::-1]
    # Compare the original string with its reverse
    return s == reversed_s

print(is_palindrome("racecar"))  # True
