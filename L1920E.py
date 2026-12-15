# Build Array from Permutation
class Solution:
    def buildArray(self, nums: list[int]) -> list[int]:
        ans = []
        for i in range(len(nums)):
            print(nums[nums[i]])
            ans.append(nums[nums[i]])
        return ans
