# 863/943 Test case
class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        if len(nums) == 1:
            return 0
        for i in range(0, len(nums)-1):
            left = nums[:i+1]
            right = nums[i+1:]  
            print(left)
            print(right)
            # sort_sub1 = sorted(sub1)
            # sort_sub2 = sorted(sub2)
            in_score = max(left) - min(right)
            if in_score <= k:
                return i
        return -1
