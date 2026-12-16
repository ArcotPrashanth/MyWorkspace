# Maximum Number of Coins You Can Get
class Solution:
    def maxCoins(self, piles: list[int]) -> int:
        piles.sort(reverse=True)
        res = 0
        num_of_rounds = len(piles) // 3
        for i in range(1, 2 * num_of_rounds, 2):
            res += piles[i]
        return res
