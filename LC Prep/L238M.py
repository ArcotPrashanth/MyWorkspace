# Product of Array except Self
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        size = len(nums)
        answer = [1] * size
        left_prod = 1
        right_prod = 1

        for i in range(size):
            answer[i] *= left_prod
            left_prod *= nums[i]

        for i in range(size - 1, -1, -1):
            answer[i] *= right_prod
            right_prod *= nums[i]
            
        return answer
