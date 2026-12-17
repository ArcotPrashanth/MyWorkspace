# The Two Sneaky Numbers of Digitville
class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        size = len(nums)
        seen = [False] * size
        res = []
        for num in nums:
            if seen[num]:
                res.append(num)
            else:
                seen[num] = True
        return res
