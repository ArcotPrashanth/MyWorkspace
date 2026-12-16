# Find Most Frequent Vowel and Consonant
class Solution:
    def maxFreqSum(self, s: str) -> int:
        freq = 0
        vow_freq = {}
        cons_freq = {}
        for ch in s:
            if ch in 'aeiou':
                vow_freq[ch] = vow_freq.get(ch,0) + 1
            else:
                cons_freq[ch] = cons_freq.get(ch,0) + 1
        freq = max(vow_freq.values(), default=0) + max(cons_freq.values(),default=0)
        return freq
