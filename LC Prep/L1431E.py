# Kids With the Greatest Number of Candies
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res = []
        for kid in candies:
            if kid + extraCandies >= max(candies):
                res.append(True)
            else:
                res.append(False)
        return res
