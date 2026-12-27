# Left and Right Sum Differences
class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        l_sum = 0
        res = []
        r_sum = sum(nums)

        for num in nums:
            r_sum -= num
            res.append(abs(l_sum - r_sum))
            l_sum += num
        return res
