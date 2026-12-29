# Find the Highest Altitude
class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        max_alt = sum_alt = 0
        for rise in gain:
            sum_alt += rise
            max_alt = max(max_alt, sum_alt)
        return max_alt
