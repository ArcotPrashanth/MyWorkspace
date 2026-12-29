# Move zeroes
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        size = len(nums)
        zero_idx = 0
        
        for cur in range(size):
            if nums[cur] != 0:
                nums[zero_idx], nums[cur] = nums[cur], nums[zero_idx]
                zero_idx += 1
