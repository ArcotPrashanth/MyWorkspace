# Concatenate Array With Reverse 
class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        ans = []
        rev = nums[::-1]
        ans = nums + rev
        return ans
