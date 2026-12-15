# Find Minimum Operations to Make All Elements Divisible by Three
class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        minOps = 0
        for num in nums:
            if num % 3 != 0:
                minOps += min(abs((num % 3) - 3), (num % 3))
                print(num, minOps)
        return minOps
