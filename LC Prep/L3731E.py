# Find Missing Elements
class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        min_num = min(nums)
        max_num = max(nums)
        res = []
        for num in range(min_num, max_num):
            if num not in nums:
                res.append(num)
        return res
