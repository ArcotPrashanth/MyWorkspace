# Total Waviness of Numbers in Range I
class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        res = 0
        for x in range(num1, num2+1):
            s_num = str(x)

            for i in range(1,len(s_num) - 1):
                if ((s_num[i] > s_num[i-1] and s_num[i] > s_num[i+1]) or 
                (s_num[i] < s_num[i-1] and s_num[i] < s_num[i+1])):
                    res += 1
        return res
