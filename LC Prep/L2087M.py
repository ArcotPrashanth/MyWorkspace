# Minimum Cost Homecoming of a Robot in a Grid
class Solution:
    def minCost(self, startPos: list[int], homePos: list[int], rowCosts: list[int], colCosts: list[int]) -> int:
        start_row, start_col = startPos[0], startPos[1]
        home_row, home_col = homePos[0], homePos[1]
        tot = 0

        if home_row >= start_row:
            for i in range(start_row + 1, home_row + 1):
                tot += rowCosts[i]
        else:
            for i in range(home_row, start_row):
                tot += rowCosts[i]
        
        if home_col >= start_col:
            for i in range(start_col + 1, home_col + 1):
                tot += colCosts[i]
        else:
            for i in range(home_col, start_col):
                tot += colCosts[i]
        
        return tot
