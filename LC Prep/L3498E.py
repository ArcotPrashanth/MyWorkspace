# Reverse Degree of a String
class Solution:
    def reverseDegree(self, s: str) -> int:
        rev_deg = 0
        for i in range(len(s)):
            letter_pos = ord('z') - ord(s[i]) + 1  # gives reverse alphabet positions
            rev_deg += letter_pos * (i+1)          # with reverse alphabet, string starts at i+1
        return rev_deg

        # prod_list = []
        # ind = 0
        # for i in range(len(s)):
        #     ind = abs(91 - ord(s[i]))
        #     prod_list.append(ind * i)
        # rev_deg = sum(prod_list)
        # return rev_deg
