# Is Subsequence
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        first = 0
        
        for cur in range(len(t)):
            if first < len(s) and cur < len(t):
                if t[cur] == s[first]:
                    first += 1
                cur += 1
            else: break
        
        return first == len(s)
