# 
class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        res = 0
        for num in nums:
            n = num
            d = 0
            while n > 0:
                d = n % 10
                n //= 10
                if d == digit:
                    res += 1
        return res
