# Shuffle the Array
class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        res = [0] * (2 * n)
        for i in range(2 * n):
            if i % 2 == 0:
                res[i] = nums[i // 2]
            else:
                res[i] = nums[n + i // 2]
        return res
