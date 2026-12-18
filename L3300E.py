# Minimum Element After Replacement With Digit Sum
class Solution:
    def minElement(self, nums: List[int]) -> int:
        min_x = 0
        sums = []
        for x in nums:            
            sum_x = 0
            s_nums = str(x)
            for ch in s_nums:
                sum_x = sum_x + int(ch)
            sums.append(sum_x)
        print(sums)
        return min(sums)
