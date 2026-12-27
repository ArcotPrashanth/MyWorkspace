# Find Words Containing Character
class Solution:
    def findWordsContaining(self, words: List[str], x: str) -> List[int]:
        ind_list = []
        for i in range(len(words)):
            if x in words[i]:
                ind_list.append(i)
        return ind_list
