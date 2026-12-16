# Score of a String
class Solution:
    def scoreOfString(self, s: str) -> int:
        diffs = []
        for i in range(len(s)-1):
            diffs.append(abs(ord(s[i]) - ord(s[i+1])))
        s = sum(diffs)
        return s
