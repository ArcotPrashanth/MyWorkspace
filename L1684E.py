# Count the Number of Consistent Strings
class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        res = 0
        for word in words:
            allow = True
            for ch in word:
                if ch not in allowed:
                    allow = False
            if allow == True:
                res += 1
        return res
