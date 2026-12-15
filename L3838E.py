# Weighted Word Mapping
class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:        
        word_str = ''
        for word in words:
            word_weight = 0
            for ch in word:
                ind = ord(ch) - ord('a')
                print(weights[ind], end = ' ')
                word_weight += weights[ind]
            print(word_weight)
            rem = word_weight % 26
            map_ch = chr(ord('z') - rem)
            word_str += map_ch
        return word_str
